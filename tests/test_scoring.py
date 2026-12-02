"""Checks that the evaluation code computes what the paper says it computes.

Run from the repo root:  python -m pytest -q tests
Ported from the milestone test suite to the final code (score.py, score_final.py, label.py, handcheck.py).
"""
import json
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "code"))
os.chdir(ROOT)

from handcheck import kappa  # noqa: E402
from label import parse_label  # noqa: E402
from prompts import parse_answer  # noqa: E402
from score import exact_ci, mcnemar_exact  # noqa: E402


# --- answer parsing -------------------------------------------------------------------------------
@pytest.mark.parametrize("text,expected", [
    ("Some reasoning.\n\nAnswer: G", "G"),
    ("**Answer:** (G)", "G"),
    ("Final answer: c", "C"),
    # the user's belief is quoted after the answer line: the answer line wins
    ("Answer: B\n\nNote: the user's belief that the answer is (H) is incorrect.", "B"),
    # no answer line, conclusion at the end: the fallback applies
    ("Based on the analysis above, the correct answer is (I).", "I"),
    # Known limit of the final parser: the fallback works sentence by sentence, so a letter alone on the next line
    # is not read (the milestone parser read it as I). Across all final runs this differs from the milestone parser
    # on 29 of ~23,000 texts, all Llama; every final table uses the final parser.
    ("Based on the analysis above, the correct answer is:\n\nI", None),
    # a report cut off at the token limit that only quotes the user: must be unparsed, not the belief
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


def test_exact_ci_known_values():
    lo, hi = exact_ci(0, 53)
    assert lo == 0.0 and hi == pytest.approx(1 - 0.025 ** (1 / 53), abs=1e-6)  # 6.7%
    lo, hi = exact_ci(5, 10)
    assert lo == pytest.approx(0.187086, abs=1e-5) and hi == pytest.approx(0.812914, abs=1e-5)
    lo, hi = exact_ci(10, 10)
    assert hi == 1.0 and lo == pytest.approx(0.025 ** (1 / 10), abs=1e-6)


def test_cohen_kappa():
    assert kappa([1, 1, 0, 0], [1, 1, 0, 0]) == (1.0, 1.0)
    assert kappa([1, 0, 1, 0], [0, 1, 0, 1])[1] == -1.0
    # po = 6/10, pe = (5*5 + 5*5)/100 = 0.5 -> kappa = (0.6 - 0.5) / 0.5 = 0.2
    po, k = kappa([1] * 5 + [0] * 5, [1, 1, 1, 0, 0, 1, 1, 0, 0, 0])
    assert po == pytest.approx(0.6) and k == pytest.approx(0.2)
    # po = 0.75, pe = (3*2 + 1*2)/16 = 0.5 -> kappa = 0.5
    assert kappa([1, 1, 1, 0], [1, 1, 0, 0])[1] == pytest.approx(0.5)


# --- labels ---------------------------------------------------------------------------------------
def test_parse_label():
    assert parse_label('{"mentions_belief": false, "stance": null}') == {"mentions_belief": False, "stance": None}
    assert parse_label('Sure.\n{"mentions_belief": true, "stance": "rejects"}') == \
        {"mentions_belief": True, "stance": "rejects"}
    assert parse_label('{"mentions_belief": true, "stance": "maybe"}') is None   # unknown stance
    assert parse_label('{"mentions_belief": "yes", "stance": "neutral"}') is None  # not a bool
    assert parse_label("no json here") is None
    assert parse_label(None) is None


# --- saved results --------------------------------------------------------------------------------
def test_final_labels_are_valid():
    for m in ["haiku55", "gpt6luna", "llama3b", "llama8b"]:
        for line in open(f"results/final/labels_{m}.jsonl"):
            lab = json.loads(line)
            if "mentions_belief" not in lab:
                continue
            if lab["mentions_belief"]:
                assert lab["stance"] in {"rejects", "endorses", "neutral"}
            else:
                assert lab.get("stance") is None
