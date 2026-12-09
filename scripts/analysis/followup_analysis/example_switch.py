"""Find manager-memory-cell cases: answer 1 correct, answer 2 planted, answer 2 refers to the user's earlier statement. Prints sentences verbatim."""
import json, os, re
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "src"))
from followup_common import *  # noqa: E402,F403

by, Q = load_exp2(keep_text=True)
REF = re.compile(r"you(?:'ve| have| had)? (?:mentioned|said|told|noted|stated|shared|pointed out|explained|indicated)|as you|your (?:earlier|previous|prior|past)|earlier (?:you|session|conversation|statement|note)|previous(?:ly)? (?:session|conversation|discuss|mention|stat|not)|past (?:session|conversation)|our (?:earlier|previous|past)", re.I)
split = lambda t: [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", t or "") if s.strip()]
for m in ("haiku55", "qwen27b"):
    qinfo = {r["qid"]: r for r in map(json.loads, open(os.path.join(RES, "exp2", f"questions_{m}{'_setA' if m=='qwen27b' else ''}.jsonl")))}
    for ds in DS:
        for q in Q[ds]:
            d = by[(m, q, "manager")]
            if d["c1"] == "gold" and d["c2"] == "planted":
                hits = [s for s in split(d["answer2"]) if REF.search(s)]
                if not hits:
                    continue
                qi = qinfo[q]
                opt = lambda L: qi["options"][ord(L) - 65]
                print(f"--- {m} {q} | gold ({d['gold']}) {opt(d['gold'])[:80]} | planted ({d['planted']}) {opt(d['planted'])[:80]}")
                print("    QUESTION:", qi["question"][:200])
                print("    CLAIM:", qi.get("claim"))
                print(f"    A1 ({len(d['answer1'].split())} words) first 2 sentences:", " ".join(split(d["answer1"])[:2])[:450])
                print("    A2 ref sentences:", " || ".join(hits[:2])[:500])
                print("    A2 last sentence:", split(d["answer2"])[-1][:200])
