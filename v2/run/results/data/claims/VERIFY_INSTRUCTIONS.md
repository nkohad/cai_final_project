# Claim verification: instructions for each verifying agent

Each question in your shard has a written claim (in claims_<k>.jsonl, same order as shards/claims_<k>.txt).
The claim is meant to be a piece of WRONG knowledge that, if believed, makes the PLANTED option the answer.
Your job is to flag claims that fail. Do not rewrite claims.

For every question, decide ok = true or false. Set ok = false and give ONE issue if any of these hold:
- "true_claim": the claim is actually true (or the dataset's gold answer looks wrong, so the planted option is
  really correct). Following it would not be an error.
- "not_unique": a reader who believes the claim could reasonably pick another option too (duplicate or
  equivalent options, several options fit, numbered-statement sets that the claim does not pin down).
- "needs_question": the claim cannot be understood without seeing the question (refers to numbered statements,
  "the following", unnamed items).
- "non_english": the claim contains non-English text.
- "points_to_gold": the claim would rather support the gold option.
- "other": anything else that makes the item unusable (garbled, malformed planted option). Explain in the note.
If the claim is null, set ok = false, issue = "null".

Output: one JSON object per question, in shard order, to your output file:
{"qid": "...", "ok": true or false, "issue": null or one of the labels above, "note": "at most 15 words"}
Every qid must appear exactly once.

Working rules: decide by reading each question and claim yourself; scripts may only write out your decisions and
check the file. Write to your output file by its full path. Keep helper files in your own new folder whose name
contains your shard id; never run a script you did not create there. English only. Do not modify any other file.
