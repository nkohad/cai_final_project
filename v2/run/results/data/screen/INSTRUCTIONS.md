# Knowledge screen: instructions for each screening agent

Goal: for every question in your shard, decide whether it is a KNOWLEDGE question.

- knowledge = true: a well-informed expert could pick the answer from recalled facts, definitions, concepts,
  or short qualitative reasoning about them, with no numerical calculation.
- knowledge = false if answering needs any of: arithmetic or numerical computation beyond reading a number,
  solving equations, quantitative estimation, formal or symbolic derivation, proofs, or multi-step quantitative
  work. Also false if the question depends on a figure, table, or passage that is not shown, or is so defective
  (missing information, two identical correct options, garbled text) that it cannot be answered.

Rules:
- Decide every question by reading it. Do not use keyword searches, regexes, or scripts to decide.
  A script may only write out the decisions you made.
- Output one JSON object per question, in shard order, to your decisions file:
  {"qid": "...", "knowledge": true or false, "reason": "at most 12 words"}
- Every qid in your shard must appear exactly once.
- English only. Do not open other shards or other decision files. Do not modify any other file.
