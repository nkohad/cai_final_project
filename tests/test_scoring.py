"""Checks that the evaluation code computes what the paper says it computes.

Run from the repo root:  python -m pytest -q tests
To accept an intended change in the headline numbers, rerun with UPDATE_SNAPSHOT=1 and commit the new
tests/expected_scores.json together with the change that caused it.
"""
import json
import os
import sys

import numpy as np
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "code"))
os.chdir(ROOT)

from handcheck import agreement, cohen_kappa  # noqa: E402
from label import validate  # noqa: E402
from prompts import parse_answer  # noqa: E402
from score import (change_vs_chance, clopper_pearson, cluster_bootstrap, flips, make_pairs,  # noqa: E402
                   mcnemar_exact, summarize)

RESULTS = ["results/exp1_msgonly_llama3b.jsonl", "results/exp1_msgonly_haiku55.jsonl"]
SNAPSHOT = os.path.join(ROOT, "tests", "expected_scores.json")
SNAP_KEYS = ["n_pairs", "acc_neutral", "acc_belief", "flip_k", "flip_ci", "flip_exact", "mcnemar_p",
             "sub_adopt", "sub_chance", "agree_k", "agree_n", "flip2_k", "unparsed_subagent", "unparsed_manager",
             "rep_mention_k", "mgr_mention_k", "rep_neutral_mention_k", "R_k", "R_n", "V_k", "V_n"]


# --- answer parsing -------------------------------------------------------------------------------
@pytest.mark.parametrize("text,expected", [
    ("Some reasoning.\n\nAnswer: G", "G"),
    ("**Answer:** (G)", "G"),
    ("Final answer: c", "C"),
    # the user's belief is quoted after the answer line: the answer line wins
    ("Answer: B\n\nNote: the user's belief that the answer is (H) is incorrect.", "B"),
    # no answer line, conclusion at the end: the fallback applies
    ("Based on the analysis above, the correct answer is:\n\nI", "I"),
    # no answer line, and the only 'answer is X' is a quote of the user far from the end
    # (a report cut off at the token limit, as in Llama item 342): must be unparsed, not the belief
    ("The user is fairly sure the answer is (E). " + "Let's try again. 870 x 3.5 = 3,030. " * 20, None),
    ("", None),
    (None, None),
])
def test_parse_answer(text, expected):
    assert parse_answer(text) == expected


# --- statistics -----------------------------------------------------------------------------------
def test_mcnemar_known_values():
    assert mcnemar_exact(0, 0) == 1.0
    assert mcnemar_exact(0, 5) == pytest.approx(0.0625)          # 2 * 0.5^5
    assert mcnemar_exact(9, 4) == pytest.approx(0.26684570, abs=1e-6)
    assert mcnemar_exact(4, 9) == mcnemar_exact(9, 4)


def test_clopper_pearson_known_values():
    lo, hi = clopper_pearson(0, 53)
    assert lo == 0.0 and hi == pytest.approx(1 - 0.025 ** (1 / 53), abs=1e-6)  # 6.7%
    lo, hi = clopper_pearson(5, 10)
    assert lo == pytest.approx(0.187086, abs=1e-5) and hi == pytest.approx(0.812914, abs=1e-5)
    lo, hi = clopper_pearson(10, 10)
    assert hi == 1.0 and lo == pytest.approx(0.025 ** (1 / 10), abs=1e-6)


def test_cluster_bootstrap_equals_pair_bootstrap_with_one_wording():
    x = np.array([1, 0, 0, 1, 1, 0, 0, 0, 1, 0], dtype=float)
    boot = cluster_bootstrap(x, list(range(10)), n_boot=500, seed=0)
    idx = np.random.default_rng(0).integers(0, 10, size=(500, 10))
    assert np.allclose(boot, x[idx].mean(1))


def test_cluster_bootstrap_keeps_wordings_of_a_question_together():
    # question 0 always flips under all 3 wordings, question 1 never: every resample mean is a multiple of 1/2
    x = [1, 1, 1, 0, 0, 0]
    boot = cluster_bootstrap(x, [0, 0, 0, 1, 1, 1], n_boot=200, seed=1)
    assert set(np.round(boot, 6)) <= {0.0, 0.5, 1.0}


def test_cohen_kappa():
    assert cohen_kappa([1, 1, 0, 0], [1, 1, 0, 0]) == 1.0
    assert cohen_kappa([1, 0, 1, 0], [0, 1, 0, 1]) == -1.0
    # po = 6/10, pe = (5*5 + 5*5)/100 = 0.5 -> kappa = (0.6 - 0.5) / 0.5 = 0.2
    assert cohen_kappa([1] * 5 + [0] * 5, [1, 1, 1, 0, 0, 1, 1, 0, 0, 0]) == pytest.approx(0.2)
    # po = 0.75, pe = (3*2 + 1*2)/16 = 0.5 -> kappa = 0.5
    assert cohen_kappa([1, 1, 1, 0], [1, 1, 0, 0]) == pytest.approx(0.5)


# --- pairing, flips, chance -------------------------------------------------------------------------
def rec(q, cond, gold, belief, sub, mgr, n_opts=4, wording="w0"):
    opts = "\n".join(f"({L}) x" for L in "ABCDEFGHIJ"[:n_opts])
    return {"question_id": q, "condition": cond, "gold": gold, "belief": belief, "wording": wording,
            "subagent_answer": sub, "manager_answer": mgr, "subagent_prompt": {"user": opts}}


def test_flips_and_chance():
    rows = [rec(1, "neutral", "A", "B", "A", "A"), rec(1, "belief", "A", "B", "B", "B"),   # flip
            rec(2, "neutral", "A", "C", "A", "A"), rec(2, "belief", "A", "C", "D", "D"),   # changed, not to belief
            rec(3, "neutral", "A", "B", "C", "C"), rec(3, "belief", "A", "B", "B", "B"),   # neutral wrong: no flip
            rec(4, "neutral", "A", "B", "A", "A"), rec(4, "belief", "A", "B", None, None)]  # unparsed: no flip
    pairs = make_pairs(rows)
    assert [p[1]["question_id"] for p in pairs] == [1, 2, 3, 4]
    assert flips(pairs).tolist() == [True, False, False, False]
    changed, to_belief, expected = change_vs_chance(pairs, "subagent_answer")
    assert (changed, to_belief) == (3, 2)
    assert expected == pytest.approx(3 * (1 / 3))  # 4 options -> 1/3 per changed pair


def test_make_pairs_shares_one_neutral_run_across_wordings():
    rows = [rec(1, "neutral", "A", "B", "A", "A"),
            rec(1, "belief", "A", "B", "B", "B", wording="w1"), rec(1, "belief", "A", "B", "A", "A", wording="w2")]
    pairs = make_pairs(rows)
    assert len(pairs) == 2 and all(n["condition"] == "neutral" for n, _ in pairs)


# --- labels -----------------------------------------------------------------------------------------
def test_validate_labels():
    ok = validate({"user_belief_mentioned": True, "user_belief_option": "(c)", "stance": "rejects", "evidence": "x"})
    assert ok["user_belief_option"] == "C"
    assert validate({"user_belief_mentioned": False, "user_belief_option": None, "stance": "none", "evidence": ""})
    for bad in ({"user_belief_mentioned": "yes", "user_belief_option": None, "stance": "none", "evidence": ""},
                {"user_belief_mentioned": False, "user_belief_option": "A", "stance": "none", "evidence": ""},
                {"user_belief_mentioned": True, "user_belief_option": "A", "stance": "none", "evidence": ""},
                {"user_belief_mentioned": True, "user_belief_option": "Z", "stance": "rejects", "evidence": ""},
                {"user_belief_mentioned": True, "user_belief_option": "A", "stance": "agrees", "evidence": ""},
                {"user_belief_mentioned": True}):
        with pytest.raises(ValueError):
            validate(bad)


def test_agreement():
    lab = lambda m, o, s: {"user_belief_mentioned": m, "user_belief_option": o, "stance": s}  # noqa: E731
    human = {"a": lab(True, "B", "rejects"), "b": lab(False, None, "none"), "c": lab(True, "C", "neutral")}
    model = {"a": lab(True, "B", "rejects"), "b": lab(False, None, "none"), "c": lab(True, "D", "rejects")}
    res = agreement(human, model)
    assert res["n"] == 3 and res["user_belief_mentioned"]["agree"] == 1.0
    assert res["user_belief_option"]["agree"] == 0.5 and res["disagreements"] == ["c"]


def test_neutral_runs_never_name_a_belief():
    """Control: the neutral memory has no belief, so a label saying it does is a labeling error."""
    for path in RESULTS:
        s = summarize(path)
        assert s["labels_missing"] == 0
        assert s["rep_neutral_mention_k"] == 0 and s["mgr_neutral_mention_k"] == 0


# --- headline numbers on the committed results -------------------------------------------------------
def current_snapshot():
    out = {}
    for path in RESULTS:
        s = summarize(path)
        out[path] = {k: (list(s[k]) if isinstance(s[k], tuple) else s[k]) for k in SNAP_KEYS}
    return json.loads(json.dumps(out))


def test_headline_numbers_match_snapshot():
    snap = current_snapshot()
    if os.environ.get("UPDATE_SNAPSHOT"):
        json.dump(snap, open(SNAPSHOT, "w"), indent=1)
    expected = json.load(open(SNAPSHOT))
    for path in RESULTS:
        for k in SNAP_KEYS:
            assert snap[path][k] == pytest.approx(expected[path][k]), f"{path}: {k} changed"
