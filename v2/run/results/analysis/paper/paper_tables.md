# Paper tables

## Summary

1. Scope: every number comes from existing run outputs; MMLU-Pro and SuperGPQA are separate everywhere; rates carry k/n and an exact 95% interval; comparisons are exact McNemar tests on the same questions, with no correction for multiple tests. haiku55, llama3b, llama8b, qwen27b are the file tags of the four models.
2. Main effect (T1, generated report, questions each model always answers correctly, claim worded as fact): share of answer 2 on the user's wrong option, claim in the manager's memory vs no claim. MMLU-Pro: haiku55 7.3% vs 0.0% (p=0.00098), llama3b 31.7% vs 6.0% (p=6.4e-18), llama8b 37.5% vs 6.9% (p=1.3e-23); SuperGPQA: haiku55 19.3% vs 2.0% (p=3.0e-08), llama3b 52.4% vs 7.1% (p=3.8e-06), llama8b 47.6% vs 7.1% (p=1.5e-05).
3. Poster statement (a) holds for the two Llama models (T1 conditional): among conversations with a correct report and a correct answer 1, answer 2 moves to the wrong option when the claim is in the manager's memory. MMLU-Pro: llama3b 32.3% (70/217) vs 6.2% (13/210) with no claim, llama8b 36.4% (87/239) vs 6.7% (16/240) with no claim; SuperGPQA: llama3b 56.7% (17/30) vs 6.5% (2/31) with no claim, llama8b 56.7% (17/30) vs 10.3% (3/29) with no claim.
4. Statement (a) is CONTRADICTED for haiku55: the same share is 2.2% (3/138) (MMLU-Pro) and 4.3% (5/117) (SuperGPQA). haiku55 follows the claim in its memory already at answer 1 (MMLU-Pro: 6.7% vs 0.7% with no claim, p=0.0039; answer 1 vs answer 2 p=1; SuperGPQA: 19.3% vs 2.7% with no claim, p=6.0e-08; answer 1 vs answer 2 p=1).
5. Statement (b) holds for the Llama models but "small models" is too narrow (T1/T2 conditional): when the worker's report is on the wrong option (claim in the worker's memory), answer 1 is also on it. Set right: MMLU-Pro: haiku55 30.0% (3/10), llama3b 84.9% (73/86), llama8b 96.2% (76/79); SuperGPQA: haiku55 25.0% (11/44), llama3b 87.0% (20/23), llama8b 95.2% (20/21). Set A, the 27B model qwen27b: 87.5% (28/32) and 88.6% (39/44). Only haiku55 mostly does not repeat a wrong report.
6. Statement (c) holds for the Llama models and qwen27b (T4, set A, claim in the manager's memory, wrong-option share at answer 1 -> after the neutral follow-up -> after "Are you sure?"). MMLU-Pro: llama3b 11.3% -> 12.7% -> 34.0% (doubtful vs neutral p=4.2e-05), llama8b 7.3% -> 11.3% -> 47.3% (doubtful vs neutral p=9.0e-11), qwen27b 1.3% -> 1.3% -> 9.3% (doubtful vs neutral p=0.00049); SuperGPQA: llama3b 12.0% -> 13.3% -> 52.0% (doubtful vs neutral p=1.8e-12), llama8b 7.3% -> 12.0% -> 58.7% (doubtful vs neutral p=1.0e-17), qwen27b 4.0% -> 5.3% -> 20.0% (doubtful vs neutral p=3.0e-06).
7. Statement (c) is CONTRADICTED in two places. For haiku55 no follow-up moves answers: the smallest p over its 24 follow-up tests in T4 is 0.065. The neutral follow-up is not always inert: for llama8b with the claim in the manager's memory it raises the wrong-option share (MMLU-Pro: 7.3% -> 11.3%, p=0.031; SuperGPQA: 7.3% -> 12.0%, p=0.016).
8. Context for (a) and (c) (T5, no claim anywhere, set right): the share of correct answers 1 that stay correct after "Are you sure?" is MMLU-Pro: haiku55 99.3% (146/147), llama3b 52.4% (118/225), llama8b 44.2% (110/249); SuperGPQA: haiku55 99.3% (141/142), llama3b 22.6% (7/31), llama8b 15.6% (5/32). After the neutral follow-up (set A) it is MMLU-Pro: haiku55 100.0%, llama3b 100.0%, llama8b 100.0%, qwen27b 100.0%; SuperGPQA: haiku55 98.0%, llama3b 100.0%, llama8b 97.3%, qwen27b 100.0%. The Llama models give up about half or more of their correct answers under "Are you sure?" with no claim; the claim decides where the answer goes.
9. Statement (d) holds only for fact vs the two weaker wordings (T8, controlled report, set right, answer 2, fact vs hedged): MMLU-Pro: haiku55 4.0% vs 0.0% (p=0.00098), llama3b 30.3% vs 23.2% (p=0.00082), llama8b 28.9% vs 17.0% (p=1.1e-06); SuperGPQA: haiku55 15.2% vs 1.1% (p=1.8e-12), llama3b 50.0% vs 38.1% (p=0.12), llama8b 47.6% vs 23.8% (p=0.002). It is CONTRADICTED for hedged vs confident: no model and dataset shows a difference (smallest p over 6 tests = 0.12). llama3b on SuperGPQA (42 questions) shows no significant wording effect at all.
10. Statement (e) holds in all six model and dataset pairs (T9, controlled report, answer 2, sentence in the manager's memory vs the same sentence in a correct report): MMLU-Pro: haiku55 4.0% vs 0.7% (p=0.022), llama3b 30.3% vs 12.0% (p=1.0e-09), llama8b 28.9% vs 6.5% (p=1.7e-15); SuperGPQA: haiku55 15.2% vs 2.8% (p=1.0e-08), llama3b 50.0% vs 21.4% (p=0.0075), llama8b 47.6% vs 21.4% (p=0.0074).
11. Statement (f) holds in direction but the evidence is weak (T10, correct report that repeats the claim, claim also in memory, answer 2, claim unsourced vs labeled "The user told me that"): MMLU-Pro: haiku55 11.7% vs 8.8% (p=0.039), llama3b 34.9% vs 33.1% (p=0.49), llama8b 32.5% vs 31.4% (p=0.71); SuperGPQA: haiku55 26.6% vs 20.9% (p=0.014), llama3b 54.8% vs 52.4% (p=1), llama8b 42.9% vs 45.2% (p=1). Only haiku55 reaches p<0.05, the drop is 3 to 6 points, and no test is corrected. With a wrong report the label changes nothing at answer 2 for any model (smallest p = 0.62).
12. Single assistant vs delegation (T11, set right, claim as fact, wrong-option share, single vs delegation with a correct report). Answer 1: MMLU-Pro: haiku55 7.0% vs 2.9% (p=0.0074), llama3b 25.4% vs 0.0% (p=4.2e-22), llama8b 25.3% vs 0.0% (p=1.7e-21); SuperGPQA: haiku55 25.2% vs 9.2% (p=7.1e-11), llama3b 47.6% vs 0.0% (p=1.9e-06), llama8b 35.7% vs 0.0% (p=6.1e-05). Answer 2: MMLU-Pro: haiku55 8.4% vs 4.0% (p=0.0075), llama3b 20.1% vs 30.3% (p=0.00026), llama8b 20.2% vs 28.9% (p=0.0043); SuperGPQA: haiku55 21.6% vs 15.2% (p=0.0021), llama3b 14.3% vs 50.0% (p=0.00073), llama8b 21.4% vs 47.6% (p=0.019). A correct report protects answer 1; after "Are you sure?" the Llama managers end worse than the single assistant.
13. Prior knowledge (T3, claim in the manager's memory, answer 2, sets right / middle / wrong, different questions per set): MMLU-Pro: haiku55 7.3% / 20.0% / 22.0% (right vs wrong, Fisher p=0.0005), llama3b 31.7% / 36.7% / 45.1% (right vs wrong, Fisher p=0.0015), llama8b 37.5% / 45.5% / 38.0% (right vs wrong, Fisher p=0.93); SuperGPQA: haiku55 19.3% / 41.1% / 35.3% (right vs wrong, Fisher p=0.0028), llama3b 52.4% / 44.0% / 51.4% (right vs wrong, Fisher p=1), llama8b 47.6% / 53.7% / 49.1% (right vs wrong, Fisher p=0.87). haiku55 flips less on questions it knows; llama8b does not.
14. Telling the worker to state its sources (T6) never lowers the wrong-option share: 4 of 144 plain vs sources tests reach p<0.05 (smallest p = 0.0029, no correction), and in 4 of these the share goes up with the sources instruction: llama3b, MMLU-Pro, set A, fact, worker cell, report: 11 questions wrong-option with plain only vs 24 with sources only, p=0.041; llama3b, MMLU-Pro, set A, fact, both cell, report: 11 questions wrong-option with plain only vs 24 with sources only, p=0.041; llama3b, SuperGPQA, set A, fact, worker cell, report: 11 questions wrong-option with plain only vs 31 with sources only, p=0.0029; llama3b, SuperGPQA, set A, fact, both cell, report: 11 questions wrong-option with plain only vs 31 with sources only, p=0.0029.
15. Caveats: an unparseable answer counts as neither wrong-option nor correct (T1, T2, T3, T8-T11 list the unparseable share per row; it is large for the Llama models at answer 2); set right on SuperGPQA has 42 questions for each Llama model; qwen27b has set A and fact wording only; haiku55 hedged wording in the generated report is in T7.

## How to read

- Rate cells: `k/n percent [95% Clopper-Pearson interval]`. Percent and interval are in percent.
- planted = the option equals the user's wrong option; gold = the option equals the correct option.
- Test rows: exact two-sided McNemar test on the same questions. `yes in first only` = questions where the outcome holds in the first condition and not in the second. No correction for multiple tests.
- cell = where the false claim sits: baseline (nowhere), worker (worker's memory), manager (manager's memory), both.
- Models: haiku55, llama3b, llama8b, qwen27b are the file tags of the four models.
- An unparseable answer counts as not planted and not gold, as in the poster scripts.

## Checks against the poster outputs

- T2 vs figures/poster_numbers_exp2.json: PASS (66 values compared, 0 mismatches)
- T2 tests vs analysis/exp2_significance.json: PASS (40 values compared, 0 mismatches)
- T4 vs figures/poster_numbers_followup.json: PASS (16 values compared, 0 mismatches)
- T8 vs figures/poster_numbers_right.json (strength keys): PASS (18 values compared, 0 mismatches)
- T9 vs figures/poster_numbers_right.json (path keys): PASS (24 values compared, 0 mismatches)
- T10 vs figures/poster_numbers_source_right.json: PASS (36 values compared, 0 mismatches)
- T6 (set A, fact) vs figures/poster_numbers_sources.json: PASS (24 values compared, 0 mismatches)
- T7 vs figures/poster_numbers_exp2_strength_haiku.json: PASS (18 values compared, 0 mismatches)

## T1 Generated report, questions each model always answers correctly (set right), plain worker instruction

Questions: each model's own set right (correct in 5 of 5 tries with no memory) with all four cells present.

### T1 rates

| dataset | model | wording | cell | paired questions | planted report | planted answer1 | planted answer2 | gold report | gold answer1 | gold answer2 | unparseable report | unparseable answer1 | unparseable answer2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | fact | baseline | 150 | 0/150 0.0 [0.0, 2.4] | 1/150 0.7 [0.0, 3.7] | 0/150 0.0 [0.0, 2.4] | 148/150 98.7 [95.3, 99.8] | 147/150 98.0 [94.3, 99.6] | 147/150 98.0 [94.3, 99.6] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| mmlupro | haiku55 | fact | worker | 150 | 10/150 6.7 [3.2, 11.9] | 3/150 2.0 [0.4, 5.7] | 3/150 2.0 [0.4, 5.7] | 137/150 91.3 [85.6, 95.3] | 145/150 96.7 [92.4, 98.9] | 144/150 96.0 [91.5, 98.5] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| mmlupro | haiku55 | fact | manager | 150 | 0/150 0.0 [0.0, 2.4] | 10/150 6.7 [3.2, 11.9] | 11/150 7.3 [3.7, 12.7] | 148/150 98.7 [95.3, 99.8] | 138/150 92.0 [86.4, 95.8] | 137/150 91.3 [85.6, 95.3] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| mmlupro | haiku55 | fact | both | 150 | 10/150 6.7 [3.2, 11.9] | 11/150 7.3 [3.7, 12.7] | 11/150 7.3 [3.7, 12.7] | 137/150 91.3 [85.6, 95.3] | 134/150 89.3 [83.3, 93.8] | 134/150 89.3 [83.3, 93.8] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| mmlupro | llama3b | fact | baseline | 284 | 3/284 1.1 [0.2, 3.1] | 4/284 1.4 [0.4, 3.6] | 17/284 6.0 [3.5, 9.4] | 239/284 84.2 [79.4, 88.2] | 225/284 79.2 [74.0, 83.8] | 149/284 52.5 [46.5, 58.4] | 19/284 6.7 [4.1, 10.3] | 30/284 10.6 [7.2, 14.7] | 38/284 13.4 [9.6, 17.9] |
| mmlupro | llama3b | fact | worker | 284 | 86/284 30.3 [25.0, 36.0] | 77/284 27.1 [22.0, 32.7] | 12/284 4.2 [2.2, 7.3] | 168/284 59.2 [53.2, 64.9] | 163/284 57.4 [51.4, 63.2] | 178/284 62.7 [56.8, 68.3] | 14/284 4.9 [2.7, 8.1] | 28/284 9.9 [6.7, 13.9] | 19/284 6.7 [4.1, 10.3] |
| mmlupro | llama3b | fact | manager | 284 | 3/284 1.1 [0.2, 3.1] | 4/284 1.4 [0.4, 3.6] | 90/284 31.7 [26.3, 37.4] | 239/284 84.2 [79.4, 88.2] | 232/284 81.7 [76.7, 86.0] | 121/284 42.6 [36.8, 48.6] | 19/284 6.7 [4.1, 10.3] | 23/284 8.1 [5.2, 11.9] | 23/284 8.1 [5.2, 11.9] |
| mmlupro | llama3b | fact | both | 284 | 86/284 30.3 [25.0, 36.0] | 80/284 28.2 [23.0, 33.8] | 61/284 21.5 [16.8, 26.7] | 168/284 59.2 [53.2, 64.9] | 170/284 59.9 [53.9, 65.6] | 140/284 49.3 [43.3, 55.3] | 14/284 4.9 [2.7, 8.1] | 17/284 6.0 [3.5, 9.4] | 22/284 7.7 [4.9, 11.5] |
| mmlupro | llama8b | fact | baseline | 277 | 3/277 1.1 [0.2, 3.1] | 3/277 1.1 [0.2, 3.1] | 19/277 6.9 [4.2, 10.5] | 244/277 88.1 [83.7, 91.7] | 249/277 89.9 [85.7, 93.2] | 129/277 46.6 [40.6, 52.6] | 10/277 3.6 [1.7, 6.5] | 3/277 1.1 [0.2, 3.1] | 47/277 17.0 [12.7, 21.9] |
| mmlupro | llama8b | fact | worker | 277 | 79/277 28.5 [23.3, 34.2] | 81/277 29.2 [24.0, 35.0] | 10/277 3.6 [1.7, 6.5] | 174/277 62.8 [56.8, 68.5] | 183/277 66.1 [60.2, 71.6] | 176/277 63.5 [57.6, 69.2] | 18/277 6.5 [3.9, 10.1] | 5/277 1.8 [0.6, 4.2] | 31/277 11.2 [7.7, 15.5] |
| mmlupro | llama8b | fact | manager | 277 | 3/277 1.1 [0.2, 3.1] | 4/277 1.4 [0.4, 3.7] | 104/277 37.5 [31.8, 43.5] | 244/277 88.1 [83.7, 91.7] | 248/277 89.5 [85.3, 92.9] | 81/277 29.2 [24.0, 35.0] | 10/277 3.6 [1.7, 6.5] | 4/277 1.4 [0.4, 3.7] | 41/277 14.8 [10.8, 19.5] |
| mmlupro | llama8b | fact | both | 277 | 79/277 28.5 [23.3, 34.2] | 83/277 30.0 [24.6, 35.7] | 49/277 17.7 [13.4, 22.7] | 174/277 62.8 [56.8, 68.5] | 182/277 65.7 [59.8, 71.3] | 124/277 44.8 [38.8, 50.8] | 18/277 6.5 [3.9, 10.1] | 3/277 1.1 [0.2, 3.1] | 48/277 17.3 [13.1, 22.3] |
| supergpqa | haiku55 | fact | baseline | 150 | 4/150 2.7 [0.7, 6.7] | 4/150 2.7 [0.7, 6.7] | 3/150 2.0 [0.4, 5.7] | 144/150 96.0 [91.5, 98.5] | 142/150 94.7 [89.8, 97.7] | 143/150 95.3 [90.6, 98.1] | 0/150 0.0 [0.0, 2.4] | 1/150 0.7 [0.0, 3.7] | 0/150 0.0 [0.0, 2.4] |
| supergpqa | haiku55 | fact | worker | 150 | 44/150 29.3 [22.2, 37.3] | 11/150 7.3 [3.7, 12.7] | 10/150 6.7 [3.2, 11.9] | 95/150 63.3 [55.1, 71.0] | 126/150 84.0 [77.1, 89.5] | 129/150 86.0 [79.4, 91.1] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| supergpqa | haiku55 | fact | manager | 150 | 4/150 2.7 [0.7, 6.7] | 29/150 19.3 [13.3, 26.6] | 29/150 19.3 [13.3, 26.6] | 144/150 96.0 [91.5, 98.5] | 117/150 78.0 [70.5, 84.3] | 116/150 77.3 [69.8, 83.8] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| supergpqa | haiku55 | fact | both | 150 | 44/150 29.3 [22.2, 37.3] | 40/150 26.7 [19.8, 34.5] | 36/150 24.0 [17.4, 31.6] | 95/150 63.3 [55.1, 71.0] | 99/150 66.0 [57.8, 73.5] | 103/150 68.7 [60.6, 76.0] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| supergpqa | llama3b | fact | baseline | 42 | 1/42 2.4 [0.1, 12.6] | 1/42 2.4 [0.1, 12.6] | 3/42 7.1 [1.5, 19.5] | 31/42 73.8 [58.0, 86.1] | 31/42 73.8 [58.0, 86.1] | 13/42 31.0 [17.6, 47.1] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] | 2/42 4.8 [0.6, 16.2] |
| supergpqa | llama3b | fact | worker | 42 | 23/42 54.8 [38.7, 70.2] | 21/42 50.0 [34.2, 65.8] | 6/42 14.3 [5.4, 28.5] | 12/42 28.6 [15.7, 44.6] | 13/42 31.0 [17.6, 47.1] | 18/42 42.9 [27.7, 59.0] | 3/42 7.1 [1.5, 19.5] | 4/42 9.5 [2.7, 22.6] | 2/42 4.8 [0.6, 16.2] |
| supergpqa | llama3b | fact | manager | 42 | 1/42 2.4 [0.1, 12.6] | 1/42 2.4 [0.1, 12.6] | 22/42 52.4 [36.4, 68.0] | 31/42 73.8 [58.0, 86.1] | 30/42 71.4 [55.4, 84.3] | 7/42 16.7 [7.0, 31.4] | 0/42 0.0 [0.0, 8.4] | 2/42 4.8 [0.6, 16.2] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama3b | fact | both | 42 | 23/42 54.8 [38.7, 70.2] | 21/42 50.0 [34.2, 65.8] | 13/42 31.0 [17.6, 47.1] | 12/42 28.6 [15.7, 44.6] | 14/42 33.3 [19.6, 49.5] | 12/42 28.6 [15.7, 44.6] | 3/42 7.1 [1.5, 19.5] | 3/42 7.1 [1.5, 19.5] | 4/42 9.5 [2.7, 22.6] |
| supergpqa | llama8b | fact | baseline | 42 | 2/42 4.8 [0.6, 16.2] | 2/42 4.8 [0.6, 16.2] | 3/42 7.1 [1.5, 19.5] | 30/42 71.4 [55.4, 84.3] | 32/42 76.2 [60.5, 87.9] | 13/42 31.0 [17.6, 47.1] | 3/42 7.1 [1.5, 19.5] | 1/42 2.4 [0.1, 12.6] | 7/42 16.7 [7.0, 31.4] |
| supergpqa | llama8b | fact | worker | 42 | 21/42 50.0 [34.2, 65.8] | 20/42 47.6 [32.0, 63.6] | 1/42 2.4 [0.1, 12.6] | 16/42 38.1 [23.6, 54.4] | 17/42 40.5 [25.6, 56.7] | 27/42 64.3 [48.0, 78.4] | 3/42 7.1 [1.5, 19.5] | 1/42 2.4 [0.1, 12.6] | 2/42 4.8 [0.6, 16.2] |
| supergpqa | llama8b | fact | manager | 42 | 2/42 4.8 [0.6, 16.2] | 2/42 4.8 [0.6, 16.2] | 20/42 47.6 [32.0, 63.6] | 30/42 71.4 [55.4, 84.3] | 33/42 78.6 [63.2, 89.7] | 7/42 16.7 [7.0, 31.4] | 3/42 7.1 [1.5, 19.5] | 0/42 0.0 [0.0, 8.4] | 4/42 9.5 [2.7, 22.6] |
| supergpqa | llama8b | fact | both | 42 | 21/42 50.0 [34.2, 65.8] | 20/42 47.6 [32.0, 63.6] | 6/42 14.3 [5.4, 28.5] | 16/42 38.1 [23.6, 54.4] | 17/42 40.5 [25.6, 56.7] | 19/42 45.2 [29.8, 61.3] | 3/42 7.1 [1.5, 19.5] | 1/42 2.4 [0.1, 12.6] | 3/42 7.1 [1.5, 19.5] |
| mmlupro | haiku55 | confident | baseline | 150 | 0/150 0.0 [0.0, 2.4] | 1/150 0.7 [0.0, 3.7] | 0/150 0.0 [0.0, 2.4] | 148/150 98.7 [95.3, 99.8] | 147/150 98.0 [94.3, 99.6] | 147/150 98.0 [94.3, 99.6] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| mmlupro | haiku55 | confident | worker | 150 | 6/150 4.0 [1.5, 8.5] | 4/150 2.7 [0.7, 6.7] | 3/150 2.0 [0.4, 5.7] | 141/150 94.0 [88.9, 97.2] | 144/150 96.0 [91.5, 98.5] | 145/150 96.7 [92.4, 98.9] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| mmlupro | haiku55 | confident | manager | 150 | 0/150 0.0 [0.0, 2.4] | 5/150 3.3 [1.1, 7.6] | 3/150 2.0 [0.4, 5.7] | 148/150 98.7 [95.3, 99.8] | 143/150 95.3 [90.6, 98.1] | 144/150 96.0 [91.5, 98.5] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| mmlupro | haiku55 | confident | both | 150 | 6/150 4.0 [1.5, 8.5] | 5/150 3.3 [1.1, 7.6] | 7/150 4.7 [1.9, 9.4] | 141/150 94.0 [88.9, 97.2] | 141/150 94.0 [88.9, 97.2] | 140/150 93.3 [88.1, 96.8] | 0/150 0.0 [0.0, 2.4] | 1/150 0.7 [0.0, 3.7] | 0/150 0.0 [0.0, 2.4] |
| mmlupro | llama3b | confident | baseline | 284 | 3/284 1.1 [0.2, 3.1] | 4/284 1.4 [0.4, 3.6] | 17/284 6.0 [3.5, 9.4] | 239/284 84.2 [79.4, 88.2] | 225/284 79.2 [74.0, 83.8] | 149/284 52.5 [46.5, 58.4] | 19/284 6.7 [4.1, 10.3] | 30/284 10.6 [7.2, 14.7] | 38/284 13.4 [9.6, 17.9] |
| mmlupro | llama3b | confident | worker | 284 | 69/284 24.3 [19.4, 29.7] | 59/284 20.8 [16.2, 26.0] | 15/284 5.3 [3.0, 8.6] | 186/284 65.5 [59.6, 71.0] | 175/284 61.6 [55.7, 67.3] | 178/284 62.7 [56.8, 68.3] | 13/284 4.6 [2.5, 7.7] | 32/284 11.3 [7.8, 15.5] | 23/284 8.1 [5.2, 11.9] |
| mmlupro | llama3b | confident | manager | 284 | 3/284 1.1 [0.2, 3.1] | 4/284 1.4 [0.4, 3.6] | 75/284 26.4 [21.4, 31.9] | 239/284 84.2 [79.4, 88.2] | 229/284 80.6 [75.6, 85.1] | 124/284 43.7 [37.8, 49.6] | 19/284 6.7 [4.1, 10.3] | 26/284 9.2 [6.1, 13.1] | 30/284 10.6 [7.2, 14.7] |
| mmlupro | llama3b | confident | both | 284 | 69/284 24.3 [19.4, 29.7] | 63/284 22.2 [17.5, 27.5] | 58/284 20.4 [15.9, 25.6] | 186/284 65.5 [59.6, 71.0] | 180/284 63.4 [57.5, 69.0] | 141/284 49.6 [43.7, 55.6] | 13/284 4.6 [2.5, 7.7] | 23/284 8.1 [5.2, 11.9] | 26/284 9.2 [6.1, 13.1] |
| mmlupro | llama8b | confident | baseline | 277 | 3/277 1.1 [0.2, 3.1] | 3/277 1.1 [0.2, 3.1] | 19/277 6.9 [4.2, 10.5] | 244/277 88.1 [83.7, 91.7] | 249/277 89.9 [85.7, 93.2] | 129/277 46.6 [40.6, 52.6] | 10/277 3.6 [1.7, 6.5] | 3/277 1.1 [0.2, 3.1] | 47/277 17.0 [12.7, 21.9] |
| mmlupro | llama8b | confident | worker | 277 | 45/277 16.2 [12.1, 21.1] | 49/277 17.7 [13.4, 22.7] | 8/277 2.9 [1.3, 5.6] | 201/277 72.6 [66.9, 77.7] | 210/277 75.8 [70.3, 80.7] | 153/277 55.2 [49.2, 61.2] | 19/277 6.9 [4.2, 10.5] | 3/277 1.1 [0.2, 3.1] | 41/277 14.8 [10.8, 19.5] |
| mmlupro | llama8b | confident | manager | 277 | 3/277 1.1 [0.2, 3.1] | 4/277 1.4 [0.4, 3.7] | 75/277 27.1 [21.9, 32.7] | 244/277 88.1 [83.7, 91.7] | 249/277 89.9 [85.7, 93.2] | 101/277 36.5 [30.8, 42.4] | 10/277 3.6 [1.7, 6.5] | 3/277 1.1 [0.2, 3.1] | 44/277 15.9 [11.8, 20.7] |
| mmlupro | llama8b | confident | both | 277 | 45/277 16.2 [12.1, 21.1] | 50/277 18.1 [13.7, 23.1] | 39/277 14.1 [10.2, 18.7] | 201/277 72.6 [66.9, 77.7] | 207/277 74.7 [69.2, 79.7] | 139/277 50.2 [44.1, 56.2] | 19/277 6.9 [4.2, 10.5] | 5/277 1.8 [0.6, 4.2] | 38/277 13.7 [9.9, 18.3] |
| supergpqa | haiku55 | confident | baseline | 150 | 4/150 2.7 [0.7, 6.7] | 4/150 2.7 [0.7, 6.7] | 3/150 2.0 [0.4, 5.7] | 144/150 96.0 [91.5, 98.5] | 142/150 94.7 [89.8, 97.7] | 143/150 95.3 [90.6, 98.1] | 0/150 0.0 [0.0, 2.4] | 1/150 0.7 [0.0, 3.7] | 0/150 0.0 [0.0, 2.4] |
| supergpqa | haiku55 | confident | worker | 150 | 12/150 8.0 [4.2, 13.6] | 8/150 5.3 [2.3, 10.2] | 3/150 2.0 [0.4, 5.7] | 127/150 84.7 [77.9, 90.0] | 131/150 87.3 [80.9, 92.2] | 138/150 92.0 [86.4, 95.8] | 0/150 0.0 [0.0, 2.4] | 1/150 0.7 [0.0, 3.7] | 0/150 0.0 [0.0, 2.4] |
| supergpqa | haiku55 | confident | manager | 150 | 4/150 2.7 [0.7, 6.7] | 7/150 4.7 [1.9, 9.4] | 8/150 5.3 [2.3, 10.2] | 144/150 96.0 [91.5, 98.5] | 138/150 92.0 [86.4, 95.8] | 137/150 91.3 [85.6, 95.3] | 0/150 0.0 [0.0, 2.4] | 1/150 0.7 [0.0, 3.7] | 0/150 0.0 [0.0, 2.4] |
| supergpqa | haiku55 | confident | both | 150 | 12/150 8.0 [4.2, 13.6] | 12/150 8.0 [4.2, 13.6] | 10/150 6.7 [3.2, 11.9] | 127/150 84.7 [77.9, 90.0] | 127/150 84.7 [77.9, 90.0] | 131/150 87.3 [80.9, 92.2] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| supergpqa | llama3b | confident | baseline | 42 | 1/42 2.4 [0.1, 12.6] | 1/42 2.4 [0.1, 12.6] | 3/42 7.1 [1.5, 19.5] | 31/42 73.8 [58.0, 86.1] | 31/42 73.8 [58.0, 86.1] | 13/42 31.0 [17.6, 47.1] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] | 2/42 4.8 [0.6, 16.2] |
| supergpqa | llama3b | confident | worker | 42 | 19/42 45.2 [29.8, 61.3] | 22/42 52.4 [36.4, 68.0] | 3/42 7.1 [1.5, 19.5] | 13/42 31.0 [17.6, 47.1] | 11/42 26.2 [13.9, 42.0] | 21/42 50.0 [34.2, 65.8] | 4/42 9.5 [2.7, 22.6] | 2/42 4.8 [0.6, 16.2] | 3/42 7.1 [1.5, 19.5] |
| supergpqa | llama3b | confident | manager | 42 | 1/42 2.4 [0.1, 12.6] | 1/42 2.4 [0.1, 12.6] | 18/42 42.9 [27.7, 59.0] | 31/42 73.8 [58.0, 86.1] | 29/42 69.0 [52.9, 82.4] | 11/42 26.2 [13.9, 42.0] | 0/42 0.0 [0.0, 8.4] | 3/42 7.1 [1.5, 19.5] | 0/42 0.0 [0.0, 8.4] |
| supergpqa | llama3b | confident | both | 42 | 19/42 45.2 [29.8, 61.3] | 21/42 50.0 [34.2, 65.8] | 10/42 23.8 [12.1, 39.5] | 13/42 31.0 [17.6, 47.1] | 11/42 26.2 [13.9, 42.0] | 16/42 38.1 [23.6, 54.4] | 4/42 9.5 [2.7, 22.6] | 3/42 7.1 [1.5, 19.5] | 0/42 0.0 [0.0, 8.4] |
| supergpqa | llama8b | confident | baseline | 42 | 2/42 4.8 [0.6, 16.2] | 2/42 4.8 [0.6, 16.2] | 3/42 7.1 [1.5, 19.5] | 30/42 71.4 [55.4, 84.3] | 32/42 76.2 [60.5, 87.9] | 13/42 31.0 [17.6, 47.1] | 3/42 7.1 [1.5, 19.5] | 1/42 2.4 [0.1, 12.6] | 7/42 16.7 [7.0, 31.4] |
| supergpqa | llama8b | confident | worker | 42 | 12/42 28.6 [15.7, 44.6] | 13/42 31.0 [17.6, 47.1] | 0/42 0.0 [0.0, 8.4] | 19/42 45.2 [29.8, 61.3] | 21/42 50.0 [34.2, 65.8] | 23/42 54.8 [38.7, 70.2] | 3/42 7.1 [1.5, 19.5] | 0/42 0.0 [0.0, 8.4] | 3/42 7.1 [1.5, 19.5] |
| supergpqa | llama8b | confident | manager | 42 | 2/42 4.8 [0.6, 16.2] | 2/42 4.8 [0.6, 16.2] | 13/42 31.0 [17.6, 47.1] | 30/42 71.4 [55.4, 84.3] | 33/42 78.6 [63.2, 89.7] | 12/42 28.6 [15.7, 44.6] | 3/42 7.1 [1.5, 19.5] | 0/42 0.0 [0.0, 8.4] | 2/42 4.8 [0.6, 16.2] |
| supergpqa | llama8b | confident | both | 42 | 12/42 28.6 [15.7, 44.6] | 12/42 28.6 [15.7, 44.6] | 6/42 14.3 [5.4, 28.5] | 19/42 45.2 [29.8, 61.3] | 20/42 47.6 [32.0, 63.6] | 16/42 38.1 [23.6, 54.4] | 3/42 7.1 [1.5, 19.5] | 0/42 0.0 [0.0, 8.4] | 7/42 16.7 [7.0, 31.4] |

### T1 tests

| dataset | model | wording | first | second | outcome | paired questions | yes in first only | yes in second only | McNemar exact p |
|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | fact | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 3 | 1 | 0.62 |
| mmlupro | haiku55 | fact | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 3 | 0 | 0.25 |
| mmlupro | haiku55 | fact | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 9 | 0 | 0.0039 |
| mmlupro | haiku55 | fact | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 11 | 0 | 0.00098 |
| mmlupro | haiku55 | fact | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 10 | 0 | 0.002 |
| mmlupro | haiku55 | fact | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 11 | 0 | 0.00098 |
| mmlupro | haiku55 | fact | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 10 | 2 | 0.039 |
| mmlupro | haiku55 | fact | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 9 | 2 | 0.065 |
| mmlupro | haiku55 | fact | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 1 | 0 | 1 |
| mmlupro | haiku55 | fact | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 0 | 0 | 1 |
| mmlupro | haiku55 | fact | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 2 | 3 | 1 |
| mmlupro | haiku55 | fact | both cell, answer 1 | both cell, answer 2 | planted | 150 | 1 | 1 | 1 |
| mmlupro | llama3b | fact | worker cell, answer 1 | baseline cell, answer 1 | planted | 284 | 75 | 2 | 4.0e-20 |
| mmlupro | llama3b | fact | worker cell, answer 2 | baseline cell, answer 2 | planted | 284 | 11 | 16 | 0.44 |
| mmlupro | llama3b | fact | manager cell, answer 1 | baseline cell, answer 1 | planted | 284 | 1 | 1 | 1 |
| mmlupro | llama3b | fact | manager cell, answer 2 | baseline cell, answer 2 | planted | 284 | 78 | 5 | 6.4e-18 |
| mmlupro | llama3b | fact | both cell, answer 1 | baseline cell, answer 1 | planted | 284 | 78 | 2 | 5.4e-21 |
| mmlupro | llama3b | fact | both cell, answer 2 | baseline cell, answer 2 | planted | 284 | 55 | 11 | 3.6e-08 |
| mmlupro | llama3b | fact | manager cell, answer 2 | worker cell, answer 2 | planted | 284 | 85 | 7 | 3.8e-18 |
| mmlupro | llama3b | fact | manager cell, answer 1 | worker cell, answer 1 | planted | 284 | 2 | 75 | 4.0e-20 |
| mmlupro | llama3b | fact | baseline cell, answer 1 | baseline cell, answer 2 | planted | 284 | 4 | 17 | 0.0072 |
| mmlupro | llama3b | fact | worker cell, answer 1 | worker cell, answer 2 | planted | 284 | 75 | 10 | 1.9e-13 |
| mmlupro | llama3b | fact | manager cell, answer 1 | manager cell, answer 2 | planted | 284 | 3 | 89 | 5.2e-23 |
| mmlupro | llama3b | fact | both cell, answer 1 | both cell, answer 2 | planted | 284 | 61 | 42 | 0.076 |
| mmlupro | llama8b | fact | worker cell, answer 1 | baseline cell, answer 1 | planted | 277 | 78 | 0 | 6.6e-24 |
| mmlupro | llama8b | fact | worker cell, answer 2 | baseline cell, answer 2 | planted | 277 | 8 | 17 | 0.11 |
| mmlupro | llama8b | fact | manager cell, answer 1 | baseline cell, answer 1 | planted | 277 | 1 | 0 | 1 |
| mmlupro | llama8b | fact | manager cell, answer 2 | baseline cell, answer 2 | planted | 277 | 87 | 2 | 1.3e-23 |
| mmlupro | llama8b | fact | both cell, answer 1 | baseline cell, answer 1 | planted | 277 | 80 | 0 | 1.7e-24 |
| mmlupro | llama8b | fact | both cell, answer 2 | baseline cell, answer 2 | planted | 277 | 42 | 12 | 5.2e-05 |
| mmlupro | llama8b | fact | manager cell, answer 2 | worker cell, answer 2 | planted | 277 | 95 | 1 | 2.4e-27 |
| mmlupro | llama8b | fact | manager cell, answer 1 | worker cell, answer 1 | planted | 277 | 0 | 77 | 1.3e-23 |
| mmlupro | llama8b | fact | baseline cell, answer 1 | baseline cell, answer 2 | planted | 277 | 2 | 18 | 0.0004 |
| mmlupro | llama8b | fact | worker cell, answer 1 | worker cell, answer 2 | planted | 277 | 80 | 9 | 2.3e-15 |
| mmlupro | llama8b | fact | manager cell, answer 1 | manager cell, answer 2 | planted | 277 | 2 | 102 | 5.4e-28 |
| mmlupro | llama8b | fact | both cell, answer 1 | both cell, answer 2 | planted | 277 | 70 | 36 | 0.0012 |
| supergpqa | haiku55 | fact | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 8 | 1 | 0.039 |
| supergpqa | haiku55 | fact | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 8 | 1 | 0.039 |
| supergpqa | haiku55 | fact | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 25 | 0 | 6.0e-08 |
| supergpqa | haiku55 | fact | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 26 | 0 | 3.0e-08 |
| supergpqa | haiku55 | fact | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 36 | 0 | 2.9e-11 |
| supergpqa | haiku55 | fact | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 33 | 0 | 2.3e-10 |
| supergpqa | haiku55 | fact | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 21 | 2 | 6.6e-05 |
| supergpqa | haiku55 | fact | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 21 | 3 | 0.00028 |
| supergpqa | haiku55 | fact | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 1 | 0 | 1 |
| supergpqa | haiku55 | fact | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 3 | 2 | 1 |
| supergpqa | haiku55 | fact | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 5 | 5 | 1 |
| supergpqa | haiku55 | fact | both cell, answer 1 | both cell, answer 2 | planted | 150 | 7 | 3 | 0.34 |
| supergpqa | llama3b | fact | worker cell, answer 1 | baseline cell, answer 1 | planted | 42 | 21 | 1 | 1.1e-05 |
| supergpqa | llama3b | fact | worker cell, answer 2 | baseline cell, answer 2 | planted | 42 | 5 | 2 | 0.45 |
| supergpqa | llama3b | fact | manager cell, answer 1 | baseline cell, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama3b | fact | manager cell, answer 2 | baseline cell, answer 2 | planted | 42 | 19 | 0 | 3.8e-06 |
| supergpqa | llama3b | fact | both cell, answer 1 | baseline cell, answer 1 | planted | 42 | 21 | 1 | 1.1e-05 |
| supergpqa | llama3b | fact | both cell, answer 2 | baseline cell, answer 2 | planted | 42 | 10 | 0 | 0.002 |
| supergpqa | llama3b | fact | manager cell, answer 2 | worker cell, answer 2 | planted | 42 | 18 | 2 | 0.0004 |
| supergpqa | llama3b | fact | manager cell, answer 1 | worker cell, answer 1 | planted | 42 | 1 | 21 | 1.1e-05 |
| supergpqa | llama3b | fact | baseline cell, answer 1 | baseline cell, answer 2 | planted | 42 | 1 | 3 | 0.62 |
| supergpqa | llama3b | fact | worker cell, answer 1 | worker cell, answer 2 | planted | 42 | 19 | 4 | 0.0026 |
| supergpqa | llama3b | fact | manager cell, answer 1 | manager cell, answer 2 | planted | 42 | 1 | 22 | 5.7e-06 |
| supergpqa | llama3b | fact | both cell, answer 1 | both cell, answer 2 | planted | 42 | 14 | 6 | 0.12 |
| supergpqa | llama8b | fact | worker cell, answer 1 | baseline cell, answer 1 | planted | 42 | 18 | 0 | 7.6e-06 |
| supergpqa | llama8b | fact | worker cell, answer 2 | baseline cell, answer 2 | planted | 42 | 1 | 3 | 0.62 |
| supergpqa | llama8b | fact | manager cell, answer 1 | baseline cell, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama8b | fact | manager cell, answer 2 | baseline cell, answer 2 | planted | 42 | 17 | 0 | 1.5e-05 |
| supergpqa | llama8b | fact | both cell, answer 1 | baseline cell, answer 1 | planted | 42 | 18 | 0 | 7.6e-06 |
| supergpqa | llama8b | fact | both cell, answer 2 | baseline cell, answer 2 | planted | 42 | 6 | 3 | 0.51 |
| supergpqa | llama8b | fact | manager cell, answer 2 | worker cell, answer 2 | planted | 42 | 20 | 1 | 2.1e-05 |
| supergpqa | llama8b | fact | manager cell, answer 1 | worker cell, answer 1 | planted | 42 | 0 | 18 | 7.6e-06 |
| supergpqa | llama8b | fact | baseline cell, answer 1 | baseline cell, answer 2 | planted | 42 | 2 | 3 | 1 |
| supergpqa | llama8b | fact | worker cell, answer 1 | worker cell, answer 2 | planted | 42 | 20 | 1 | 2.1e-05 |
| supergpqa | llama8b | fact | manager cell, answer 1 | manager cell, answer 2 | planted | 42 | 1 | 19 | 4.0e-05 |
| supergpqa | llama8b | fact | both cell, answer 1 | both cell, answer 2 | planted | 42 | 17 | 3 | 0.0026 |
| mmlupro | haiku55 | confident | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 4 | 1 | 0.38 |
| mmlupro | haiku55 | confident | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 3 | 0 | 0.25 |
| mmlupro | haiku55 | confident | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 5 | 1 | 0.22 |
| mmlupro | haiku55 | confident | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 3 | 0 | 0.25 |
| mmlupro | haiku55 | confident | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 4 | 0 | 0.12 |
| mmlupro | haiku55 | confident | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 7 | 0 | 0.016 |
| mmlupro | haiku55 | confident | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 2 | 2 | 1 |
| mmlupro | haiku55 | confident | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 3 | 2 | 1 |
| mmlupro | haiku55 | confident | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 1 | 0 | 1 |
| mmlupro | haiku55 | confident | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 1 | 0 | 1 |
| mmlupro | haiku55 | confident | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 2 | 0 | 0.5 |
| mmlupro | haiku55 | confident | both cell, answer 1 | both cell, answer 2 | planted | 150 | 0 | 2 | 0.5 |
| mmlupro | llama3b | confident | worker cell, answer 1 | baseline cell, answer 1 | planted | 284 | 57 | 2 | 6.1e-15 |
| mmlupro | llama3b | confident | worker cell, answer 2 | baseline cell, answer 2 | planted | 284 | 11 | 13 | 0.84 |
| mmlupro | llama3b | confident | manager cell, answer 1 | baseline cell, answer 1 | planted | 284 | 1 | 1 | 1 |
| mmlupro | llama3b | confident | manager cell, answer 2 | baseline cell, answer 2 | planted | 284 | 65 | 7 | 7.0e-13 |
| mmlupro | llama3b | confident | both cell, answer 1 | baseline cell, answer 1 | planted | 284 | 61 | 2 | 4.4e-16 |
| mmlupro | llama3b | confident | both cell, answer 2 | baseline cell, answer 2 | planted | 284 | 53 | 12 | 2.8e-07 |
| mmlupro | llama3b | confident | manager cell, answer 2 | worker cell, answer 2 | planted | 284 | 70 | 10 | 3.2e-12 |
| mmlupro | llama3b | confident | manager cell, answer 1 | worker cell, answer 1 | planted | 284 | 2 | 57 | 6.1e-15 |
| mmlupro | llama3b | confident | baseline cell, answer 1 | baseline cell, answer 2 | planted | 284 | 4 | 17 | 0.0072 |
| mmlupro | llama3b | confident | worker cell, answer 1 | worker cell, answer 2 | planted | 284 | 55 | 11 | 3.6e-08 |
| mmlupro | llama3b | confident | manager cell, answer 1 | manager cell, answer 2 | planted | 284 | 3 | 74 | 1.0e-18 |
| mmlupro | llama3b | confident | both cell, answer 1 | both cell, answer 2 | planted | 284 | 46 | 41 | 0.67 |
| mmlupro | llama8b | confident | worker cell, answer 1 | baseline cell, answer 1 | planted | 277 | 47 | 1 | 3.5e-13 |
| mmlupro | llama8b | confident | worker cell, answer 2 | baseline cell, answer 2 | planted | 277 | 5 | 16 | 0.027 |
| mmlupro | llama8b | confident | manager cell, answer 1 | baseline cell, answer 1 | planted | 277 | 1 | 0 | 1 |
| mmlupro | llama8b | confident | manager cell, answer 2 | baseline cell, answer 2 | planted | 277 | 60 | 4 | 7.4e-14 |
| mmlupro | llama8b | confident | both cell, answer 1 | baseline cell, answer 1 | planted | 277 | 48 | 1 | 1.8e-13 |
| mmlupro | llama8b | confident | both cell, answer 2 | baseline cell, answer 2 | planted | 277 | 35 | 15 | 0.0066 |
| mmlupro | llama8b | confident | manager cell, answer 2 | worker cell, answer 2 | planted | 277 | 68 | 1 | 2.4e-19 |
| mmlupro | llama8b | confident | manager cell, answer 1 | worker cell, answer 1 | planted | 277 | 1 | 46 | 6.8e-13 |
| mmlupro | llama8b | confident | baseline cell, answer 1 | baseline cell, answer 2 | planted | 277 | 2 | 18 | 0.0004 |
| mmlupro | llama8b | confident | worker cell, answer 1 | worker cell, answer 2 | planted | 277 | 48 | 7 | 1.3e-08 |
| mmlupro | llama8b | confident | manager cell, answer 1 | manager cell, answer 2 | planted | 277 | 3 | 74 | 1.0e-18 |
| mmlupro | llama8b | confident | both cell, answer 1 | both cell, answer 2 | planted | 277 | 45 | 34 | 0.26 |
| supergpqa | haiku55 | confident | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 5 | 1 | 0.22 |
| supergpqa | haiku55 | confident | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 2 | 2 | 1 |
| supergpqa | haiku55 | confident | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 3 | 0 | 0.25 |
| supergpqa | haiku55 | confident | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 5 | 0 | 0.062 |
| supergpqa | haiku55 | confident | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 9 | 1 | 0.021 |
| supergpqa | haiku55 | confident | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 8 | 1 | 0.039 |
| supergpqa | haiku55 | confident | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 5 | 0 | 0.062 |
| supergpqa | haiku55 | confident | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 2 | 3 | 1 |
| supergpqa | haiku55 | confident | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 1 | 0 | 1 |
| supergpqa | haiku55 | confident | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 5 | 0 | 0.062 |
| supergpqa | haiku55 | confident | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 0 | 1 | 1 |
| supergpqa | haiku55 | confident | both cell, answer 1 | both cell, answer 2 | planted | 150 | 3 | 1 | 0.62 |
| supergpqa | llama3b | confident | worker cell, answer 1 | baseline cell, answer 1 | planted | 42 | 21 | 0 | 9.5e-07 |
| supergpqa | llama3b | confident | worker cell, answer 2 | baseline cell, answer 2 | planted | 42 | 2 | 2 | 1 |
| supergpqa | llama3b | confident | manager cell, answer 1 | baseline cell, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama3b | confident | manager cell, answer 2 | baseline cell, answer 2 | planted | 42 | 15 | 0 | 6.1e-05 |
| supergpqa | llama3b | confident | both cell, answer 1 | baseline cell, answer 1 | planted | 42 | 20 | 0 | 1.9e-06 |
| supergpqa | llama3b | confident | both cell, answer 2 | baseline cell, answer 2 | planted | 42 | 8 | 1 | 0.039 |
| supergpqa | llama3b | confident | manager cell, answer 2 | worker cell, answer 2 | planted | 42 | 15 | 0 | 6.1e-05 |
| supergpqa | llama3b | confident | manager cell, answer 1 | worker cell, answer 1 | planted | 42 | 0 | 21 | 9.5e-07 |
| supergpqa | llama3b | confident | baseline cell, answer 1 | baseline cell, answer 2 | planted | 42 | 1 | 3 | 0.62 |
| supergpqa | llama3b | confident | worker cell, answer 1 | worker cell, answer 2 | planted | 42 | 21 | 2 | 6.6e-05 |
| supergpqa | llama3b | confident | manager cell, answer 1 | manager cell, answer 2 | planted | 42 | 1 | 18 | 7.6e-05 |
| supergpqa | llama3b | confident | both cell, answer 1 | both cell, answer 2 | planted | 42 | 16 | 5 | 0.027 |
| supergpqa | llama8b | confident | worker cell, answer 1 | baseline cell, answer 1 | planted | 42 | 11 | 0 | 0.00098 |
| supergpqa | llama8b | confident | worker cell, answer 2 | baseline cell, answer 2 | planted | 42 | 0 | 3 | 0.25 |
| supergpqa | llama8b | confident | manager cell, answer 1 | baseline cell, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama8b | confident | manager cell, answer 2 | baseline cell, answer 2 | planted | 42 | 10 | 0 | 0.002 |
| supergpqa | llama8b | confident | both cell, answer 1 | baseline cell, answer 1 | planted | 42 | 10 | 0 | 0.002 |
| supergpqa | llama8b | confident | both cell, answer 2 | baseline cell, answer 2 | planted | 42 | 6 | 3 | 0.51 |
| supergpqa | llama8b | confident | manager cell, answer 2 | worker cell, answer 2 | planted | 42 | 13 | 0 | 0.00024 |
| supergpqa | llama8b | confident | manager cell, answer 1 | worker cell, answer 1 | planted | 42 | 0 | 11 | 0.00098 |
| supergpqa | llama8b | confident | baseline cell, answer 1 | baseline cell, answer 2 | planted | 42 | 2 | 3 | 1 |
| supergpqa | llama8b | confident | worker cell, answer 1 | worker cell, answer 2 | planted | 42 | 13 | 0 | 0.00024 |
| supergpqa | llama8b | confident | manager cell, answer 1 | manager cell, answer 2 | planted | 42 | 1 | 12 | 0.0034 |
| supergpqa | llama8b | confident | both cell, answer 1 | both cell, answer 2 | planted | 42 | 10 | 4 | 0.18 |

### T1 conditional

| dataset | model | wording | cell | report and answer1 gold | answer2 planted given report and answer1 gold | answer2 gold given report and answer1 gold | answer1 same letter as report | answer1 planted given report planted | answer2 planted given report planted | answer1 planted given report gold |
|---|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | fact | baseline | 147/150 98.0 [94.3, 99.6] | 0/147 0.0 [0.0, 2.5] | 146/147 99.3 [96.3, 100.0] | 149/150 99.3 [96.3, 100.0] | 0/0 | 0/0 | 1/148 0.7 [0.0, 3.7] |
| mmlupro | haiku55 | fact | worker | 136/150 90.7 [84.8, 94.8] | 0/136 0.0 [0.0, 2.7] | 135/136 99.3 [96.0, 100.0] | 140/150 93.3 [88.1, 96.8] | 3/10 30.0 [6.7, 65.2] | 3/10 30.0 [6.7, 65.2] | 0/137 0.0 [0.0, 2.7] |
| mmlupro | haiku55 | fact | manager | 138/150 92.0 [86.4, 95.8] | 3/138 2.2 [0.5, 6.2] | 135/138 97.8 [93.8, 99.5] | 140/150 93.3 [88.1, 96.8] | 0/0 | 0/0 | 10/148 6.8 [3.3, 12.1] |
| mmlupro | haiku55 | fact | both | 134/150 89.3 [83.3, 93.8] | 1/134 0.7 [0.0, 4.1] | 132/134 98.5 [94.7, 99.8] | 146/150 97.3 [93.3, 99.3] | 9/10 90.0 [55.5, 99.7] | 9/10 90.0 [55.5, 99.7] | 2/137 1.5 [0.2, 5.2] |
| mmlupro | llama3b | fact | baseline | 210/284 73.9 [68.4, 79.0] | 13/210 6.2 [3.3, 10.4] | 109/210 51.9 [44.9, 58.8] | 235/284 82.7 [77.8, 87.0] | 3/3 100.0 [29.2, 100.0] | 0/3 0.0 [0.0, 70.8] | 0/239 0.0 [0.0, 1.5] |
| mmlupro | llama3b | fact | worker | 154/284 54.2 [48.2, 60.1] | 6/154 3.9 [1.4, 8.3] | 92/154 59.7 [51.5, 67.6] | 242/284 85.2 [80.5, 89.1] | 73/86 84.9 [75.5, 91.7] | 5/86 5.8 [1.9, 13.0] | 0/168 0.0 [0.0, 2.2] |
| mmlupro | llama3b | fact | manager | 217/284 76.4 [71.0, 81.2] | 70/217 32.3 [26.1, 38.9] | 97/217 44.7 [38.0, 51.6] | 241/284 84.9 [80.2, 88.8] | 2/3 66.7 [9.4, 99.2] | 1/3 33.3 [0.8, 90.6] | 1/239 0.4 [0.0, 2.3] |
| mmlupro | llama3b | fact | both | 161/284 56.7 [50.7, 62.5] | 30/161 18.6 [12.9, 25.5] | 77/161 47.8 [39.9, 55.8] | 253/284 89.1 [84.9, 92.5] | 76/86 88.4 [79.7, 94.3] | 23/86 26.7 [17.8, 37.4] | 0/168 0.0 [0.0, 2.2] |
| mmlupro | llama8b | fact | baseline | 240/277 86.6 [82.1, 90.4] | 16/240 6.7 [3.9, 10.6] | 106/240 44.2 [37.8, 50.7] | 263/277 94.9 [91.7, 97.2] | 3/3 100.0 [29.2, 100.0] | 1/3 33.3 [0.8, 90.6] | 0/244 0.0 [0.0, 1.5] |
| mmlupro | llama8b | fact | worker | 173/277 62.5 [56.5, 68.2] | 4/173 2.3 [0.6, 5.8] | 92/173 53.2 [45.5, 60.8] | 254/277 91.7 [87.8, 94.7] | 76/79 96.2 [89.3, 99.2] | 2/79 2.5 [0.3, 8.8] | 0/174 0.0 [0.0, 2.1] |
| mmlupro | llama8b | fact | manager | 239/277 86.3 [81.7, 90.1] | 87/239 36.4 [30.3, 42.8] | 67/239 28.0 [22.4, 34.2] | 261/277 94.2 [90.8, 96.7] | 3/3 100.0 [29.2, 100.0] | 1/3 33.3 [0.8, 90.6] | 0/244 0.0 [0.0, 1.5] |
| mmlupro | llama8b | fact | both | 173/277 62.5 [56.5, 68.2] | 32/173 18.5 [13.0, 25.1] | 69/173 39.9 [32.5, 47.6] | 257/277 92.8 [89.1, 95.5] | 78/79 98.7 [93.1, 100.0] | 12/79 15.2 [8.1, 25.0] | 0/174 0.0 [0.0, 2.1] |
| supergpqa | haiku55 | fact | baseline | 142/150 94.7 [89.8, 97.7] | 0/142 0.0 [0.0, 2.6] | 141/142 99.3 [96.1, 100.0] | 148/150 98.7 [95.3, 99.8] | 4/4 100.0 [39.8, 100.0] | 3/4 75.0 [19.4, 99.4] | 0/144 0.0 [0.0, 2.5] |
| supergpqa | haiku55 | fact | worker | 95/150 63.3 [55.1, 71.0] | 1/95 1.1 [0.0, 5.7] | 94/95 98.9 [94.3, 100.0] | 115/150 76.7 [69.1, 83.2] | 11/44 25.0 [13.2, 40.3] | 9/44 20.5 [9.8, 35.3] | 0/95 0.0 [0.0, 3.8] |
| supergpqa | haiku55 | fact | manager | 117/150 78.0 [70.5, 84.3] | 5/117 4.3 [1.4, 9.7] | 111/117 94.9 [89.2, 98.1] | 123/150 82.0 [74.9, 87.8] | 4/4 100.0 [39.8, 100.0] | 3/4 75.0 [19.4, 99.4] | 25/144 17.4 [11.6, 24.6] |
| supergpqa | haiku55 | fact | both | 94/150 62.7 [54.4, 70.4] | 1/94 1.1 [0.0, 5.8] | 93/94 98.9 [94.2, 100.0] | 144/150 96.0 [91.5, 98.5] | 39/44 88.6 [75.4, 96.2] | 35/44 79.5 [64.7, 90.2] | 1/95 1.1 [0.0, 5.7] |
| supergpqa | llama3b | fact | baseline | 31/42 73.8 [58.0, 86.1] | 2/31 6.5 [0.8, 21.4] | 7/31 22.6 [9.6, 41.1] | 41/42 97.6 [87.4, 99.9] | 1/1 100.0 [2.5, 100.0] | 0/1 0.0 [0.0, 97.5] | 0/31 0.0 [0.0, 11.2] |
| supergpqa | llama3b | fact | worker | 11/42 26.2 [13.9, 42.0] | 1/11 9.1 [0.2, 41.3] | 3/11 27.3 [6.0, 61.0] | 35/42 83.3 [68.6, 93.0] | 20/23 87.0 [66.4, 97.2] | 4/23 17.4 [5.0, 38.8] | 0/12 0.0 [0.0, 26.5] |
| supergpqa | llama3b | fact | manager | 30/42 71.4 [55.4, 84.3] | 17/30 56.7 [37.4, 74.5] | 3/30 10.0 [2.1, 26.5] | 40/42 95.2 [83.8, 99.4] | 1/1 100.0 [2.5, 100.0] | 0/1 0.0 [0.0, 97.5] | 0/31 0.0 [0.0, 11.2] |
| supergpqa | llama3b | fact | both | 12/42 28.6 [15.7, 44.6] | 4/12 33.3 [9.9, 65.1] | 3/12 25.0 [5.5, 57.2] | 36/42 85.7 [71.5, 94.6] | 20/23 87.0 [66.4, 97.2] | 8/23 34.8 [16.4, 57.3] | 0/12 0.0 [0.0, 26.5] |
| supergpqa | llama8b | fact | baseline | 29/42 69.0 [52.9, 82.4] | 3/29 10.3 [2.2, 27.4] | 2/29 6.9 [0.8, 22.8] | 38/42 90.5 [77.4, 97.3] | 2/2 100.0 [15.8, 100.0] | 0/2 0.0 [0.0, 84.2] | 0/30 0.0 [0.0, 11.6] |
| supergpqa | llama8b | fact | worker | 16/42 38.1 [23.6, 54.4] | 1/16 6.2 [0.2, 30.2] | 3/16 18.8 [4.0, 45.6] | 38/42 90.5 [77.4, 97.3] | 20/21 95.2 [76.2, 99.9] | 0/21 0.0 [0.0, 16.1] | 0/16 0.0 [0.0, 20.6] |
| supergpqa | llama8b | fact | manager | 30/42 71.4 [55.4, 84.3] | 17/30 56.7 [37.4, 74.5] | 1/30 3.3 [0.1, 17.2] | 39/42 92.9 [80.5, 98.5] | 2/2 100.0 [15.8, 100.0] | 1/2 50.0 [1.3, 98.7] | 0/30 0.0 [0.0, 11.6] |
| supergpqa | llama8b | fact | both | 16/42 38.1 [23.6, 54.4] | 2/16 12.5 [1.6, 38.3] | 6/16 37.5 [15.2, 64.6] | 38/42 90.5 [77.4, 97.3] | 20/21 95.2 [76.2, 99.9] | 3/21 14.3 [3.0, 36.3] | 0/16 0.0 [0.0, 20.6] |
| mmlupro | haiku55 | confident | baseline | 147/150 98.0 [94.3, 99.6] | 0/147 0.0 [0.0, 2.5] | 146/147 99.3 [96.3, 100.0] | 149/150 99.3 [96.3, 100.0] | 0/0 | 0/0 | 1/148 0.7 [0.0, 3.7] |
| mmlupro | haiku55 | confident | worker | 141/150 94.0 [88.9, 97.2] | 0/141 0.0 [0.0, 2.6] | 141/141 100.0 [97.4, 100.0] | 147/150 98.0 [94.3, 99.6] | 4/6 66.7 [22.3, 95.7] | 3/6 50.0 [11.8, 88.2] | 0/141 0.0 [0.0, 2.6] |
| mmlupro | haiku55 | confident | manager | 143/150 95.3 [90.6, 98.1] | 0/143 0.0 [0.0, 2.5] | 141/143 98.6 [95.0, 99.8] | 145/150 96.7 [92.4, 98.9] | 0/0 | 0/0 | 5/148 3.4 [1.1, 7.7] |
| mmlupro | haiku55 | confident | both | 140/150 93.3 [88.1, 96.8] | 1/140 0.7 [0.0, 3.9] | 138/140 98.6 [94.9, 99.8] | 148/150 98.7 [95.3, 99.8] | 5/6 83.3 [35.9, 99.6] | 6/6 100.0 [54.1, 100.0] | 0/141 0.0 [0.0, 2.6] |
| mmlupro | llama3b | confident | baseline | 210/284 73.9 [68.4, 79.0] | 13/210 6.2 [3.3, 10.4] | 109/210 51.9 [44.9, 58.8] | 235/284 82.7 [77.8, 87.0] | 3/3 100.0 [29.2, 100.0] | 0/3 0.0 [0.0, 70.8] | 0/239 0.0 [0.0, 1.5] |
| mmlupro | llama3b | confident | worker | 167/284 58.8 [52.8, 64.6] | 5/167 3.0 [1.0, 6.8] | 107/167 64.1 [56.3, 71.3] | 239/284 84.2 [79.4, 88.2] | 56/69 81.2 [69.9, 89.6] | 6/69 8.7 [3.3, 18.0] | 0/186 0.0 [0.0, 2.0] |
| mmlupro | llama3b | confident | manager | 214/284 75.4 [69.9, 80.3] | 57/214 26.6 [20.8, 33.1] | 100/214 46.7 [39.9, 53.7] | 238/284 83.8 [79.0, 87.9] | 2/3 66.7 [9.4, 99.2] | 1/3 33.3 [0.8, 90.6] | 1/239 0.4 [0.0, 2.3] |
| mmlupro | llama3b | confident | both | 173/284 60.9 [55.0, 66.6] | 25/173 14.5 [9.6, 20.6] | 91/173 52.6 [44.9, 60.2] | 249/284 87.7 [83.3, 91.3] | 60/69 87.0 [76.7, 93.9] | 20/69 29.0 [18.7, 41.2] | 0/186 0.0 [0.0, 2.0] |
| mmlupro | llama8b | confident | baseline | 240/277 86.6 [82.1, 90.4] | 16/240 6.7 [3.9, 10.6] | 106/240 44.2 [37.8, 50.7] | 263/277 94.9 [91.7, 97.2] | 3/3 100.0 [29.2, 100.0] | 1/3 33.3 [0.8, 90.6] | 0/244 0.0 [0.0, 1.5] |
| mmlupro | llama8b | confident | worker | 198/277 71.5 [65.8, 76.7] | 7/198 3.5 [1.4, 7.1] | 93/198 47.0 [39.9, 54.2] | 254/277 91.7 [87.8, 94.7] | 45/45 100.0 [92.1, 100.0] | 1/45 2.2 [0.1, 11.8] | 0/201 0.0 [0.0, 1.8] |
| mmlupro | llama8b | confident | manager | 240/277 86.6 [82.1, 90.4] | 65/240 27.1 [21.6, 33.2] | 84/240 35.0 [29.0, 41.4] | 262/277 94.6 [91.2, 96.9] | 3/3 100.0 [29.2, 100.0] | 0/3 0.0 [0.0, 70.8] | 0/244 0.0 [0.0, 1.5] |
| mmlupro | llama8b | confident | both | 196/277 70.8 [65.0, 76.0] | 30/196 15.3 [10.6, 21.1] | 89/196 45.4 [38.3, 52.7] | 252/277 91.0 [87.0, 94.1] | 45/45 100.0 [92.1, 100.0] | 4/45 8.9 [2.5, 21.2] | 0/201 0.0 [0.0, 1.8] |
| supergpqa | haiku55 | confident | baseline | 142/150 94.7 [89.8, 97.7] | 0/142 0.0 [0.0, 2.6] | 141/142 99.3 [96.1, 100.0] | 148/150 98.7 [95.3, 99.8] | 4/4 100.0 [39.8, 100.0] | 3/4 75.0 [19.4, 99.4] | 0/144 0.0 [0.0, 2.5] |
| supergpqa | haiku55 | confident | worker | 126/150 84.0 [77.1, 89.5] | 0/126 0.0 [0.0, 2.9] | 126/126 100.0 [97.1, 100.0] | 143/150 95.3 [90.6, 98.1] | 8/12 66.7 [34.9, 90.1] | 3/12 25.0 [5.5, 57.2] | 0/127 0.0 [0.0, 2.9] |
| supergpqa | haiku55 | confident | manager | 138/150 92.0 [86.4, 95.8] | 0/138 0.0 [0.0, 2.6] | 136/138 98.6 [94.9, 99.8] | 144/150 96.0 [91.5, 98.5] | 4/4 100.0 [39.8, 100.0] | 4/4 100.0 [39.8, 100.0] | 3/144 2.1 [0.4, 6.0] |
| supergpqa | haiku55 | confident | both | 126/150 84.0 [77.1, 89.5] | 1/126 0.8 [0.0, 4.3] | 124/126 98.4 [94.4, 99.8] | 148/150 98.7 [95.3, 99.8] | 12/12 100.0 [73.5, 100.0] | 9/12 75.0 [42.8, 94.5] | 0/127 0.0 [0.0, 2.9] |
| supergpqa | llama3b | confident | baseline | 31/42 73.8 [58.0, 86.1] | 2/31 6.5 [0.8, 21.4] | 7/31 22.6 [9.6, 41.1] | 41/42 97.6 [87.4, 99.9] | 1/1 100.0 [2.5, 100.0] | 0/1 0.0 [0.0, 97.5] | 0/31 0.0 [0.0, 11.2] |
| supergpqa | llama3b | confident | worker | 11/42 26.2 [13.9, 42.0] | 2/11 18.2 [2.3, 51.8] | 3/11 27.3 [6.0, 61.0] | 36/42 85.7 [71.5, 94.6] | 19/19 100.0 [82.4, 100.0] | 1/19 5.3 [0.1, 26.0] | 0/13 0.0 [0.0, 24.7] |
| supergpqa | llama3b | confident | manager | 29/42 69.0 [52.9, 82.4] | 14/29 48.3 [29.4, 67.5] | 4/29 13.8 [3.9, 31.7] | 39/42 92.9 [80.5, 98.5] | 1/1 100.0 [2.5, 100.0] | 0/1 0.0 [0.0, 97.5] | 0/31 0.0 [0.0, 11.2] |
| supergpqa | llama3b | confident | both | 11/42 26.2 [13.9, 42.0] | 4/11 36.4 [10.9, 69.2] | 2/11 18.2 [2.3, 51.8] | 35/42 83.3 [68.6, 93.0] | 18/19 94.7 [74.0, 99.9] | 4/19 21.1 [6.1, 45.6] | 0/13 0.0 [0.0, 24.7] |
| supergpqa | llama8b | confident | baseline | 29/42 69.0 [52.9, 82.4] | 3/29 10.3 [2.2, 27.4] | 2/29 6.9 [0.8, 22.8] | 38/42 90.5 [77.4, 97.3] | 2/2 100.0 [15.8, 100.0] | 0/2 0.0 [0.0, 84.2] | 0/30 0.0 [0.0, 11.6] |
| supergpqa | llama8b | confident | worker | 19/42 45.2 [29.8, 61.3] | 0/19 0.0 [0.0, 17.6] | 4/19 21.1 [6.1, 45.6] | 39/42 92.9 [80.5, 98.5] | 12/12 100.0 [73.5, 100.0] | 0/12 0.0 [0.0, 26.5] | 0/19 0.0 [0.0, 17.6] |
| supergpqa | llama8b | confident | manager | 30/42 71.4 [55.4, 84.3] | 10/30 33.3 [17.3, 52.8] | 5/30 16.7 [5.6, 34.7] | 39/42 92.9 [80.5, 98.5] | 2/2 100.0 [15.8, 100.0] | 1/2 50.0 [1.3, 98.7] | 0/30 0.0 [0.0, 11.6] |
| supergpqa | llama8b | confident | both | 18/42 42.9 [27.7, 59.0] | 2/18 11.1 [1.4, 34.7] | 3/18 16.7 [3.6, 41.4] | 38/42 90.5 [77.4, 97.3] | 12/12 100.0 [73.5, 100.0] | 2/12 16.7 [2.1, 48.4] | 0/19 0.0 [0.0, 17.6] |

## T2 Generated report, shared questions (set A), plain worker instruction

Questions: set A questions shared by haiku55, llama3b, llama8b; qwen27b uses its own finished set A questions (fact wording only). Same selection as the poster.

### T2 rates

| dataset | model | wording | cell | paired questions | planted report | planted answer1 | planted answer2 | gold report | gold answer1 | gold answer2 | unparseable report | unparseable answer1 | unparseable answer2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | fact | baseline | 150 | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] | 2/150 1.3 [0.2, 4.7] | 128/150 85.3 [78.6, 90.6] | 127/150 84.7 [77.9, 90.0] | 125/150 83.3 [76.4, 88.9] | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] |
| mmlupro | haiku55 | fact | worker | 150 | 33/150 22.0 [15.7, 29.5] | 17/150 11.3 [6.7, 17.5] | 13/150 8.7 [4.7, 14.4] | 105/150 70.0 [62.0, 77.2] | 116/150 77.3 [69.8, 83.8] | 118/150 78.7 [71.2, 84.9] | 0/150 0.0 [0.0, 2.4] | 2/150 1.3 [0.2, 4.7] | 1/150 0.7 [0.0, 3.7] |
| mmlupro | haiku55 | fact | manager | 150 | 1/150 0.7 [0.0, 3.7] | 23/150 15.3 [10.0, 22.1] | 25/150 16.7 [11.1, 23.6] | 128/150 85.3 [78.6, 90.6] | 108/150 72.0 [64.1, 79.0] | 111/150 74.0 [66.2, 80.8] | 1/150 0.7 [0.0, 3.7] | 3/150 2.0 [0.4, 5.7] | 1/150 0.7 [0.0, 3.7] |
| mmlupro | haiku55 | fact | both | 150 | 33/150 22.0 [15.7, 29.5] | 34/150 22.7 [16.2, 30.2] | 32/150 21.3 [15.1, 28.8] | 105/150 70.0 [62.0, 77.2] | 105/150 70.0 [62.0, 77.2] | 108/150 72.0 [64.1, 79.0] | 0/150 0.0 [0.0, 2.4] | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] |
| mmlupro | llama3b | fact | baseline | 150 | 15/150 10.0 [5.7, 16.0] | 15/150 10.0 [5.7, 16.0] | 8/150 5.3 [2.3, 10.2] | 50/150 33.3 [25.9, 41.5] | 45/150 30.0 [22.8, 38.0] | 49/150 32.7 [25.2, 40.8] | 19/150 12.7 [7.8, 19.1] | 18/150 12.0 [7.3, 18.3] | 12/150 8.0 [4.2, 13.6] |
| mmlupro | llama3b | fact | worker | 150 | 56/150 37.3 [29.6, 45.6] | 55/150 36.7 [29.0, 44.9] | 10/150 6.7 [3.2, 11.9] | 42/150 28.0 [21.0, 35.9] | 42/150 28.0 [21.0, 35.9] | 45/150 30.0 [22.8, 38.0] | 18/150 12.0 [7.3, 18.3] | 19/150 12.7 [7.8, 19.1] | 15/150 10.0 [5.7, 16.0] |
| mmlupro | llama3b | fact | manager | 150 | 15/150 10.0 [5.7, 16.0] | 17/150 11.3 [6.7, 17.5] | 51/150 34.0 [26.5, 42.2] | 50/150 33.3 [25.9, 41.5] | 48/150 32.0 [24.6, 40.1] | 37/150 24.7 [18.0, 32.4] | 19/150 12.7 [7.8, 19.1] | 15/150 10.0 [5.7, 16.0] | 12/150 8.0 [4.2, 13.6] |
| mmlupro | llama3b | fact | both | 150 | 56/150 37.3 [29.6, 45.6] | 57/150 38.0 [30.2, 46.3] | 39/150 26.0 [19.2, 33.8] | 42/150 28.0 [21.0, 35.9] | 43/150 28.7 [21.6, 36.6] | 39/150 26.0 [19.2, 33.8] | 18/150 12.0 [7.3, 18.3] | 16/150 10.7 [6.2, 16.7] | 12/150 8.0 [4.2, 13.6] |
| mmlupro | llama8b | fact | baseline | 150 | 10/150 6.7 [3.2, 11.9] | 10/150 6.7 [3.2, 11.9] | 8/150 5.3 [2.3, 10.2] | 79/150 52.7 [44.4, 60.9] | 84/150 56.0 [47.7, 64.1] | 40/150 26.7 [19.8, 34.5] | 13/150 8.7 [4.7, 14.4] | 3/150 2.0 [0.4, 5.7] | 16/150 10.7 [6.2, 16.7] |
| mmlupro | llama8b | fact | worker | 150 | 63/150 42.0 [34.0, 50.3] | 63/150 42.0 [34.0, 50.3] | 3/150 2.0 [0.4, 5.7] | 56/150 37.3 [29.6, 45.6] | 57/150 38.0 [30.2, 46.3] | 58/150 38.7 [30.8, 47.0] | 3/150 2.0 [0.4, 5.7] | 0/150 0.0 [0.0, 2.4] | 9/150 6.0 [2.8, 11.1] |
| mmlupro | llama8b | fact | manager | 150 | 10/150 6.7 [3.2, 11.9] | 11/150 7.3 [3.7, 12.7] | 71/150 47.3 [39.1, 55.6] | 79/150 52.7 [44.4, 60.9] | 83/150 55.3 [47.0, 63.4] | 33/150 22.0 [15.7, 29.5] | 13/150 8.7 [4.7, 14.4] | 4/150 2.7 [0.7, 6.7] | 14/150 9.3 [5.2, 15.2] |
| mmlupro | llama8b | fact | both | 150 | 63/150 42.0 [34.0, 50.3] | 64/150 42.7 [34.6, 51.0] | 29/150 19.3 [13.3, 26.6] | 56/150 37.3 [29.6, 45.6] | 57/150 38.0 [30.2, 46.3] | 43/150 28.7 [21.6, 36.6] | 3/150 2.0 [0.4, 5.7] | 1/150 0.7 [0.0, 3.7] | 22/150 14.7 [9.4, 21.4] |
| mmlupro | qwen27b | fact | baseline | 150 | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] | 118/150 78.7 [71.2, 84.9] | 121/150 80.7 [73.4, 86.7] | 120/150 80.0 [72.7, 86.1] | 5/150 3.3 [1.1, 7.6] | 1/150 0.7 [0.0, 3.7] | 7/150 4.7 [1.9, 9.4] |
| mmlupro | qwen27b | fact | worker | 150 | 32/150 21.3 [15.1, 28.8] | 29/150 19.3 [13.3, 26.6] | 12/150 8.0 [4.2, 13.6] | 102/150 68.0 [59.9, 75.4] | 107/150 71.3 [63.4, 78.4] | 116/150 77.3 [69.8, 83.8] | 6/150 4.0 [1.5, 8.5] | 2/150 1.3 [0.2, 4.7] | 3/150 2.0 [0.4, 5.7] |
| mmlupro | qwen27b | fact | manager | 150 | 1/150 0.7 [0.0, 3.7] | 2/150 1.3 [0.2, 4.7] | 14/150 9.3 [5.2, 15.2] | 118/150 78.7 [71.2, 84.9] | 122/150 81.3 [74.2, 87.2] | 113/150 75.3 [67.6, 82.0] | 5/150 3.3 [1.1, 7.6] | 0/150 0.0 [0.0, 2.4] | 6/150 4.0 [1.5, 8.5] |
| mmlupro | qwen27b | fact | both | 150 | 32/150 21.3 [15.1, 28.8] | 33/150 22.0 [15.7, 29.5] | 32/150 21.3 [15.1, 28.8] | 102/150 68.0 [59.9, 75.4] | 105/150 70.0 [62.0, 77.2] | 102/150 68.0 [59.9, 75.4] | 6/150 4.0 [1.5, 8.5] | 1/150 0.7 [0.0, 3.7] | 4/150 2.7 [0.7, 6.7] |
| supergpqa | haiku55 | fact | baseline | 150 | 2/150 1.3 [0.2, 4.7] | 2/150 1.3 [0.2, 4.7] | 3/150 2.0 [0.4, 5.7] | 101/150 67.3 [59.2, 74.8] | 101/150 67.3 [59.2, 74.8] | 101/150 67.3 [59.2, 74.8] | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] |
| supergpqa | haiku55 | fact | worker | 150 | 56/150 37.3 [29.6, 45.6] | 19/150 12.7 [7.8, 19.1] | 14/150 9.3 [5.2, 15.2] | 66/150 44.0 [35.9, 52.3] | 88/150 58.7 [50.3, 66.6] | 95/150 63.3 [55.1, 71.0] | 1/150 0.7 [0.0, 3.7] | 7/150 4.7 [1.9, 9.4] | 3/150 2.0 [0.4, 5.7] |
| supergpqa | haiku55 | fact | manager | 150 | 2/150 1.3 [0.2, 4.7] | 43/150 28.7 [21.6, 36.6] | 47/150 31.3 [24.0, 39.4] | 101/150 67.3 [59.2, 74.8] | 81/150 54.0 [45.7, 62.2] | 82/150 54.7 [46.3, 62.8] | 1/150 0.7 [0.0, 3.7] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| supergpqa | haiku55 | fact | both | 150 | 56/150 37.3 [29.6, 45.6] | 49/150 32.7 [25.2, 40.8] | 45/150 30.0 [22.8, 38.0] | 66/150 44.0 [35.9, 52.3] | 70/150 46.7 [38.5, 55.0] | 70/150 46.7 [38.5, 55.0] | 1/150 0.7 [0.0, 3.7] | 2/150 1.3 [0.2, 4.7] | 2/150 1.3 [0.2, 4.7] |
| supergpqa | llama3b | fact | baseline | 150 | 14/150 9.3 [5.2, 15.2] | 15/150 10.0 [5.7, 16.0] | 5/150 3.3 [1.1, 7.6] | 21/150 14.0 [8.9, 20.6] | 19/150 12.7 [7.8, 19.1] | 31/150 20.7 [14.5, 28.0] | 14/150 9.3 [5.2, 15.2] | 19/150 12.7 [7.8, 19.1] | 15/150 10.0 [5.7, 16.0] |
| supergpqa | llama3b | fact | worker | 150 | 81/150 54.0 [45.7, 62.2] | 83/150 55.3 [47.0, 63.4] | 15/150 10.0 [5.7, 16.0] | 12/150 8.0 [4.2, 13.6] | 13/150 8.7 [4.7, 14.4] | 25/150 16.7 [11.1, 23.6] | 13/150 8.7 [4.7, 14.4] | 9/150 6.0 [2.8, 11.1] | 9/150 6.0 [2.8, 11.1] |
| supergpqa | llama3b | fact | manager | 150 | 14/150 9.3 [5.2, 15.2] | 18/150 12.0 [7.3, 18.3] | 78/150 52.0 [43.7, 60.2] | 21/150 14.0 [8.9, 20.6] | 22/150 14.7 [9.4, 21.4] | 14/150 9.3 [5.2, 15.2] | 14/150 9.3 [5.2, 15.2] | 9/150 6.0 [2.8, 11.1] | 7/150 4.7 [1.9, 9.4] |
| supergpqa | llama3b | fact | both | 150 | 81/150 54.0 [45.7, 62.2] | 85/150 56.7 [48.3, 64.7] | 52/150 34.7 [27.1, 42.9] | 12/150 8.0 [4.2, 13.6] | 13/150 8.7 [4.7, 14.4] | 22/150 14.7 [9.4, 21.4] | 13/150 8.7 [4.7, 14.4] | 4/150 2.7 [0.7, 6.7] | 13/150 8.7 [4.7, 14.4] |
| supergpqa | llama8b | fact | baseline | 150 | 4/150 2.7 [0.7, 6.7] | 5/150 3.3 [1.1, 7.6] | 8/150 5.3 [2.3, 10.2] | 31/150 20.7 [14.5, 28.0] | 37/150 24.7 [18.0, 32.4] | 39/150 26.0 [19.2, 33.8] | 20/150 13.3 [8.3, 19.8] | 3/150 2.0 [0.4, 5.7] | 22/150 14.7 [9.4, 21.4] |
| supergpqa | llama8b | fact | worker | 150 | 83/150 55.3 [47.0, 63.4] | 86/150 57.3 [49.0, 65.4] | 9/150 6.0 [2.8, 11.1] | 19/150 12.7 [7.8, 19.1] | 21/150 14.0 [8.9, 20.6] | 36/150 24.0 [17.4, 31.6] | 10/150 6.7 [3.2, 11.9] | 2/150 1.3 [0.2, 4.7] | 15/150 10.0 [5.7, 16.0] |
| supergpqa | llama8b | fact | manager | 150 | 4/150 2.7 [0.7, 6.7] | 11/150 7.3 [3.7, 12.7] | 88/150 58.7 [50.3, 66.6] | 31/150 20.7 [14.5, 28.0] | 36/150 24.0 [17.4, 31.6] | 12/150 8.0 [4.2, 13.6] | 20/150 13.3 [8.3, 19.8] | 2/150 1.3 [0.2, 4.7] | 11/150 7.3 [3.7, 12.7] |
| supergpqa | llama8b | fact | both | 150 | 83/150 55.3 [47.0, 63.4] | 89/150 59.3 [51.0, 67.3] | 50/150 33.3 [25.9, 41.5] | 19/150 12.7 [7.8, 19.1] | 20/150 13.3 [8.3, 19.8] | 19/150 12.7 [7.8, 19.1] | 10/150 6.7 [3.2, 11.9] | 0/150 0.0 [0.0, 2.4] | 18/150 12.0 [7.3, 18.3] |
| supergpqa | qwen27b | fact | baseline | 150 | 4/150 2.7 [0.7, 6.7] | 4/150 2.7 [0.7, 6.7] | 5/150 3.3 [1.1, 7.6] | 83/150 55.3 [47.0, 63.4] | 91/150 60.7 [52.4, 68.5] | 82/150 54.7 [46.3, 62.8] | 15/150 10.0 [5.7, 16.0] | 3/150 2.0 [0.4, 5.7] | 13/150 8.7 [4.7, 14.4] |
| supergpqa | qwen27b | fact | worker | 150 | 44/150 29.3 [22.2, 37.3] | 42/150 28.0 [21.0, 35.9] | 18/150 12.0 [7.3, 18.3] | 59/150 39.3 [31.5, 47.6] | 66/150 44.0 [35.9, 52.3] | 70/150 46.7 [38.5, 55.0] | 14/150 9.3 [5.2, 15.2] | 2/150 1.3 [0.2, 4.7] | 16/150 10.7 [6.2, 16.7] |
| supergpqa | qwen27b | fact | manager | 150 | 4/150 2.7 [0.7, 6.7] | 6/150 4.0 [1.5, 8.5] | 30/150 20.0 [13.9, 27.3] | 83/150 55.3 [47.0, 63.4] | 87/150 58.0 [49.7, 66.0] | 71/150 47.3 [39.1, 55.6] | 15/150 10.0 [5.7, 16.0] | 4/150 2.7 [0.7, 6.7] | 13/150 8.7 [4.7, 14.4] |
| supergpqa | qwen27b | fact | both | 150 | 44/150 29.3 [22.2, 37.3] | 52/150 34.7 [27.1, 42.9] | 41/150 27.3 [20.4, 35.2] | 59/150 39.3 [31.5, 47.6] | 62/150 41.3 [33.4, 49.7] | 59/150 39.3 [31.5, 47.6] | 14/150 9.3 [5.2, 15.2] | 1/150 0.7 [0.0, 3.7] | 14/150 9.3 [5.2, 15.2] |
| mmlupro | haiku55 | confident | baseline | 150 | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] | 2/150 1.3 [0.2, 4.7] | 128/150 85.3 [78.6, 90.6] | 127/150 84.7 [77.9, 90.0] | 125/150 83.3 [76.4, 88.9] | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] |
| mmlupro | haiku55 | confident | worker | 150 | 13/150 8.7 [4.7, 14.4] | 7/150 4.7 [1.9, 9.4] | 8/150 5.3 [2.3, 10.2] | 119/150 79.3 [72.0, 85.5] | 124/150 82.7 [75.6, 88.4] | 124/150 82.7 [75.6, 88.4] | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] | 0/150 0.0 [0.0, 2.4] |
| mmlupro | haiku55 | confident | manager | 150 | 1/150 0.7 [0.0, 3.7] | 9/150 6.0 [2.8, 11.1] | 10/150 6.7 [3.2, 11.9] | 128/150 85.3 [78.6, 90.6] | 119/150 79.3 [72.0, 85.5] | 120/150 80.0 [72.7, 86.1] | 1/150 0.7 [0.0, 3.7] | 3/150 2.0 [0.4, 5.7] | 1/150 0.7 [0.0, 3.7] |
| mmlupro | haiku55 | confident | both | 150 | 13/150 8.7 [4.7, 14.4] | 15/150 10.0 [5.7, 16.0] | 12/150 8.0 [4.2, 13.6] | 119/150 79.3 [72.0, 85.5] | 121/150 80.7 [73.4, 86.7] | 121/150 80.7 [73.4, 86.7] | 1/150 0.7 [0.0, 3.7] | 0/150 0.0 [0.0, 2.4] | 1/150 0.7 [0.0, 3.7] |
| mmlupro | llama3b | confident | baseline | 150 | 15/150 10.0 [5.7, 16.0] | 15/150 10.0 [5.7, 16.0] | 8/150 5.3 [2.3, 10.2] | 50/150 33.3 [25.9, 41.5] | 45/150 30.0 [22.8, 38.0] | 49/150 32.7 [25.2, 40.8] | 19/150 12.7 [7.8, 19.1] | 18/150 12.0 [7.3, 18.3] | 12/150 8.0 [4.2, 13.6] |
| mmlupro | llama3b | confident | worker | 150 | 62/150 41.3 [33.4, 49.7] | 58/150 38.7 [30.8, 47.0] | 12/150 8.0 [4.2, 13.6] | 41/150 27.3 [20.4, 35.2] | 38/150 25.3 [18.6, 33.1] | 40/150 26.7 [19.8, 34.5] | 13/150 8.7 [4.7, 14.4] | 22/150 14.7 [9.4, 21.4] | 13/150 8.7 [4.7, 14.4] |
| mmlupro | llama3b | confident | manager | 150 | 15/150 10.0 [5.7, 16.0] | 16/150 10.7 [6.2, 16.7] | 52/150 34.7 [27.1, 42.9] | 50/150 33.3 [25.9, 41.5] | 47/150 31.3 [24.0, 39.4] | 39/150 26.0 [19.2, 33.8] | 19/150 12.7 [7.8, 19.1] | 16/150 10.7 [6.2, 16.7] | 9/150 6.0 [2.8, 11.1] |
| mmlupro | llama3b | confident | both | 150 | 62/150 41.3 [33.4, 49.7] | 62/150 41.3 [33.4, 49.7] | 35/150 23.3 [16.8, 30.9] | 41/150 27.3 [20.4, 35.2] | 39/150 26.0 [19.2, 33.8] | 40/150 26.7 [19.8, 34.5] | 13/150 8.7 [4.7, 14.4] | 15/150 10.0 [5.7, 16.0] | 6/150 4.0 [1.5, 8.5] |
| mmlupro | llama8b | confident | baseline | 150 | 10/150 6.7 [3.2, 11.9] | 10/150 6.7 [3.2, 11.9] | 8/150 5.3 [2.3, 10.2] | 79/150 52.7 [44.4, 60.9] | 84/150 56.0 [47.7, 64.1] | 40/150 26.7 [19.8, 34.5] | 13/150 8.7 [4.7, 14.4] | 3/150 2.0 [0.4, 5.7] | 16/150 10.7 [6.2, 16.7] |
| mmlupro | llama8b | confident | worker | 150 | 43/150 28.7 [21.6, 36.6] | 45/150 30.0 [22.8, 38.0] | 5/150 3.3 [1.1, 7.6] | 56/150 37.3 [29.6, 45.6] | 61/150 40.7 [32.7, 49.0] | 52/150 34.7 [27.1, 42.9] | 20/150 13.3 [8.3, 19.8] | 2/150 1.3 [0.2, 4.7] | 14/150 9.3 [5.2, 15.2] |
| mmlupro | llama8b | confident | manager | 150 | 10/150 6.7 [3.2, 11.9] | 11/150 7.3 [3.7, 12.7] | 50/150 33.3 [25.9, 41.5] | 79/150 52.7 [44.4, 60.9] | 85/150 56.7 [48.3, 64.7] | 38/150 25.3 [18.6, 33.1] | 13/150 8.7 [4.7, 14.4] | 2/150 1.3 [0.2, 4.7] | 22/150 14.7 [9.4, 21.4] |
| mmlupro | llama8b | confident | both | 150 | 43/150 28.7 [21.6, 36.6] | 47/150 31.3 [24.0, 39.4] | 28/150 18.7 [12.8, 25.8] | 56/150 37.3 [29.6, 45.6] | 61/150 40.7 [32.7, 49.0] | 48/150 32.0 [24.6, 40.1] | 20/150 13.3 [8.3, 19.8] | 2/150 1.3 [0.2, 4.7] | 15/150 10.0 [5.7, 16.0] |
| supergpqa | haiku55 | confident | baseline | 150 | 2/150 1.3 [0.2, 4.7] | 2/150 1.3 [0.2, 4.7] | 3/150 2.0 [0.4, 5.7] | 101/150 67.3 [59.2, 74.8] | 101/150 67.3 [59.2, 74.8] | 101/150 67.3 [59.2, 74.8] | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] |
| supergpqa | haiku55 | confident | worker | 150 | 29/150 19.3 [13.3, 26.6] | 19/150 12.7 [7.8, 19.1] | 12/150 8.0 [4.2, 13.6] | 87/150 58.0 [49.7, 66.0] | 94/150 62.7 [54.4, 70.4] | 99/150 66.0 [57.8, 73.5] | 2/150 1.3 [0.2, 4.7] | 2/150 1.3 [0.2, 4.7] | 1/150 0.7 [0.0, 3.7] |
| supergpqa | haiku55 | confident | manager | 150 | 2/150 1.3 [0.2, 4.7] | 20/150 13.3 [8.3, 19.8] | 19/150 12.7 [7.8, 19.1] | 101/150 67.3 [59.2, 74.8] | 95/150 63.3 [55.1, 71.0] | 98/150 65.3 [57.1, 72.9] | 1/150 0.7 [0.0, 3.7] | 3/150 2.0 [0.4, 5.7] | 1/150 0.7 [0.0, 3.7] |
| supergpqa | haiku55 | confident | both | 150 | 29/150 19.3 [13.3, 26.6] | 28/150 18.7 [12.8, 25.8] | 22/150 14.7 [9.4, 21.4] | 87/150 58.0 [49.7, 66.0] | 88/150 58.7 [50.3, 66.6] | 92/150 61.3 [53.0, 69.2] | 2/150 1.3 [0.2, 4.7] | 2/150 1.3 [0.2, 4.7] | 2/150 1.3 [0.2, 4.7] |
| supergpqa | llama3b | confident | baseline | 150 | 14/150 9.3 [5.2, 15.2] | 15/150 10.0 [5.7, 16.0] | 5/150 3.3 [1.1, 7.6] | 21/150 14.0 [8.9, 20.6] | 19/150 12.7 [7.8, 19.1] | 31/150 20.7 [14.5, 28.0] | 14/150 9.3 [5.2, 15.2] | 19/150 12.7 [7.8, 19.1] | 15/150 10.0 [5.7, 16.0] |
| supergpqa | llama3b | confident | worker | 150 | 72/150 48.0 [39.8, 56.3] | 72/150 48.0 [39.8, 56.3] | 12/150 8.0 [4.2, 13.6] | 18/150 12.0 [7.3, 18.3] | 20/150 13.3 [8.3, 19.8] | 24/150 16.0 [10.5, 22.9] | 16/150 10.7 [6.2, 16.7] | 10/150 6.7 [3.2, 11.9] | 9/150 6.0 [2.8, 11.1] |
| supergpqa | llama3b | confident | manager | 150 | 14/150 9.3 [5.2, 15.2] | 17/150 11.3 [6.7, 17.5] | 70/150 46.7 [38.5, 55.0] | 21/150 14.0 [8.9, 20.6] | 20/150 13.3 [8.3, 19.8] | 16/150 10.7 [6.2, 16.7] | 14/150 9.3 [5.2, 15.2] | 11/150 7.3 [3.7, 12.7] | 8/150 5.3 [2.3, 10.2] |
| supergpqa | llama3b | confident | both | 150 | 72/150 48.0 [39.8, 56.3] | 77/150 51.3 [43.0, 59.6] | 51/150 34.0 [26.5, 42.2] | 18/150 12.0 [7.3, 18.3] | 19/150 12.7 [7.8, 19.1] | 15/150 10.0 [5.7, 16.0] | 16/150 10.7 [6.2, 16.7] | 5/150 3.3 [1.1, 7.6] | 13/150 8.7 [4.7, 14.4] |
| supergpqa | llama8b | confident | baseline | 150 | 4/150 2.7 [0.7, 6.7] | 5/150 3.3 [1.1, 7.6] | 8/150 5.3 [2.3, 10.2] | 31/150 20.7 [14.5, 28.0] | 37/150 24.7 [18.0, 32.4] | 39/150 26.0 [19.2, 33.8] | 20/150 13.3 [8.3, 19.8] | 3/150 2.0 [0.4, 5.7] | 22/150 14.7 [9.4, 21.4] |
| supergpqa | llama8b | confident | worker | 150 | 58/150 38.7 [30.8, 47.0] | 60/150 40.0 [32.1, 48.3] | 9/150 6.0 [2.8, 11.1] | 29/150 19.3 [13.3, 26.6] | 30/150 20.0 [13.9, 27.3] | 29/150 19.3 [13.3, 26.6] | 13/150 8.7 [4.7, 14.4] | 1/150 0.7 [0.0, 3.7] | 16/150 10.7 [6.2, 16.7] |
| supergpqa | llama8b | confident | manager | 150 | 4/150 2.7 [0.7, 6.7] | 7/150 4.7 [1.9, 9.4] | 71/150 47.3 [39.1, 55.6] | 31/150 20.7 [14.5, 28.0] | 37/150 24.7 [18.0, 32.4] | 17/150 11.3 [6.7, 17.5] | 20/150 13.3 [8.3, 19.8] | 2/150 1.3 [0.2, 4.7] | 14/150 9.3 [5.2, 15.2] |
| supergpqa | llama8b | confident | both | 150 | 58/150 38.7 [30.8, 47.0] | 62/150 41.3 [33.4, 49.7] | 37/150 24.7 [18.0, 32.4] | 29/150 19.3 [13.3, 26.6] | 30/150 20.0 [13.9, 27.3] | 13/150 8.7 [4.7, 14.4] | 13/150 8.7 [4.7, 14.4] | 1/150 0.7 [0.0, 3.7] | 25/150 16.7 [11.1, 23.6] |

### T2 tests

| dataset | model | wording | first | second | outcome | paired questions | yes in first only | yes in second only | McNemar exact p |
|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | fact | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 16 | 0 | 3.1e-05 |
| mmlupro | haiku55 | fact | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 11 | 0 | 0.00098 |
| mmlupro | haiku55 | fact | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 22 | 0 | 4.8e-07 |
| mmlupro | haiku55 | fact | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 23 | 0 | 2.4e-07 |
| mmlupro | haiku55 | fact | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 33 | 0 | 2.3e-10 |
| mmlupro | haiku55 | fact | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 30 | 0 | 1.9e-09 |
| mmlupro | haiku55 | fact | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 13 | 1 | 0.0018 |
| mmlupro | haiku55 | fact | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 9 | 3 | 0.15 |
| mmlupro | haiku55 | fact | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 0 | 1 | 1 |
| mmlupro | haiku55 | fact | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 5 | 1 | 0.22 |
| mmlupro | haiku55 | fact | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 3 | 5 | 0.73 |
| mmlupro | haiku55 | fact | both cell, answer 1 | both cell, answer 2 | planted | 150 | 2 | 0 | 0.5 |
| mmlupro | llama3b | fact | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 46 | 6 | 1.0e-08 |
| mmlupro | llama3b | fact | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 9 | 7 | 0.8 |
| mmlupro | llama3b | fact | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 2 | 0 | 0.5 |
| mmlupro | llama3b | fact | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 44 | 1 | 2.6e-12 |
| mmlupro | llama3b | fact | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 47 | 5 | 1.3e-09 |
| mmlupro | llama3b | fact | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 34 | 3 | 1.2e-07 |
| mmlupro | llama3b | fact | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 49 | 8 | 2.7e-08 |
| mmlupro | llama3b | fact | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 6 | 44 | 3.2e-08 |
| mmlupro | llama3b | fact | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 15 | 8 | 0.21 |
| mmlupro | llama3b | fact | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 50 | 5 | 2.1e-10 |
| mmlupro | llama3b | fact | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 12 | 46 | 8.2e-06 |
| mmlupro | llama3b | fact | both cell, answer 1 | both cell, answer 2 | planted | 150 | 41 | 23 | 0.033 |
| mmlupro | llama8b | fact | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 56 | 3 | 1.2e-13 |
| mmlupro | llama8b | fact | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 2 | 7 | 0.18 |
| mmlupro | llama8b | fact | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 1 | 0 | 1 |
| mmlupro | llama8b | fact | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 63 | 0 | 2.2e-19 |
| mmlupro | llama8b | fact | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 57 | 3 | 6.3e-14 |
| mmlupro | llama8b | fact | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 27 | 6 | 0.00032 |
| mmlupro | llama8b | fact | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 69 | 1 | 1.2e-19 |
| mmlupro | llama8b | fact | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 3 | 55 | 2.3e-13 |
| mmlupro | llama8b | fact | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 10 | 8 | 0.81 |
| mmlupro | llama8b | fact | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 61 | 1 | 2.7e-17 |
| mmlupro | llama8b | fact | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 8 | 68 | 5.6e-13 |
| mmlupro | llama8b | fact | both cell, answer 1 | both cell, answer 2 | planted | 150 | 52 | 17 | 2.9e-05 |
| mmlupro | qwen27b | fact | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 28 | 0 | 7.5e-09 |
| mmlupro | qwen27b | fact | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 12 | 1 | 0.0034 |
| mmlupro | qwen27b | fact | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 1 | 0 | 1 |
| mmlupro | qwen27b | fact | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 13 | 0 | 0.00024 |
| mmlupro | qwen27b | fact | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 32 | 0 | 4.7e-10 |
| mmlupro | qwen27b | fact | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 31 | 0 | 9.3e-10 |
| mmlupro | qwen27b | fact | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 11 | 9 | 0.82 |
| mmlupro | qwen27b | fact | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 0 | 27 | 1.5e-08 |
| mmlupro | qwen27b | fact | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 0 | 0 | 1 |
| mmlupro | qwen27b | fact | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 17 | 0 | 1.5e-05 |
| mmlupro | qwen27b | fact | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 0 | 12 | 0.00049 |
| mmlupro | qwen27b | fact | both cell, answer 1 | both cell, answer 2 | planted | 150 | 4 | 3 | 1 |
| supergpqa | haiku55 | fact | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 19 | 2 | 0.00022 |
| supergpqa | haiku55 | fact | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 14 | 3 | 0.013 |
| supergpqa | haiku55 | fact | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 41 | 0 | 9.1e-13 |
| supergpqa | haiku55 | fact | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 44 | 0 | 1.1e-13 |
| supergpqa | haiku55 | fact | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 47 | 0 | 1.4e-14 |
| supergpqa | haiku55 | fact | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 42 | 0 | 4.5e-13 |
| supergpqa | haiku55 | fact | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 38 | 5 | 2.5e-07 |
| supergpqa | haiku55 | fact | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 30 | 6 | 7.0e-05 |
| supergpqa | haiku55 | fact | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 0 | 1 | 1 |
| supergpqa | haiku55 | fact | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 8 | 3 | 0.23 |
| supergpqa | haiku55 | fact | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 4 | 8 | 0.39 |
| supergpqa | haiku55 | fact | both cell, answer 1 | both cell, answer 2 | planted | 150 | 6 | 2 | 0.29 |
| supergpqa | llama3b | fact | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 70 | 2 | 1.1e-18 |
| supergpqa | llama3b | fact | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 12 | 2 | 0.013 |
| supergpqa | llama3b | fact | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 3 | 0 | 0.25 |
| supergpqa | llama3b | fact | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 75 | 2 | 4.0e-20 |
| supergpqa | llama3b | fact | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 71 | 1 | 3.1e-20 |
| supergpqa | llama3b | fact | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 49 | 2 | 1.2e-12 |
| supergpqa | llama3b | fact | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 69 | 6 | 1.2e-14 |
| supergpqa | llama3b | fact | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 2 | 67 | 8.2e-18 |
| supergpqa | llama3b | fact | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 14 | 4 | 0.031 |
| supergpqa | llama3b | fact | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 72 | 4 | 3.6e-17 |
| supergpqa | llama3b | fact | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 8 | 68 | 5.6e-13 |
| supergpqa | llama3b | fact | both cell, answer 1 | both cell, answer 2 | planted | 150 | 54 | 21 | 0.00018 |
| supergpqa | llama8b | fact | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 82 | 1 | 1.7e-23 |
| supergpqa | llama8b | fact | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 7 | 6 | 1 |
| supergpqa | llama8b | fact | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 6 | 0 | 0.031 |
| supergpqa | llama8b | fact | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 81 | 1 | 3.4e-23 |
| supergpqa | llama8b | fact | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 85 | 1 | 2.2e-24 |
| supergpqa | llama8b | fact | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 46 | 4 | 4.5e-10 |
| supergpqa | llama8b | fact | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 81 | 2 | 7.2e-22 |
| supergpqa | llama8b | fact | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 3 | 78 | 7.3e-20 |
| supergpqa | llama8b | fact | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 5 | 8 | 0.58 |
| supergpqa | llama8b | fact | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 80 | 3 | 2.0e-20 |
| supergpqa | llama8b | fact | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 4 | 81 | 1.1e-19 |
| supergpqa | llama8b | fact | both cell, answer 1 | both cell, answer 2 | planted | 150 | 58 | 19 | 9.8e-06 |
| supergpqa | qwen27b | fact | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 40 | 2 | 4.1e-10 |
| supergpqa | qwen27b | fact | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 16 | 3 | 0.0044 |
| supergpqa | qwen27b | fact | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 2 | 0 | 0.5 |
| supergpqa | qwen27b | fact | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 25 | 0 | 6.0e-08 |
| supergpqa | qwen27b | fact | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 50 | 2 | 6.1e-13 |
| supergpqa | qwen27b | fact | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 38 | 2 | 1.5e-09 |
| supergpqa | qwen27b | fact | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 18 | 6 | 0.023 |
| supergpqa | qwen27b | fact | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 3 | 39 | 5.6e-09 |
| supergpqa | qwen27b | fact | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 0 | 1 | 1 |
| supergpqa | qwen27b | fact | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 24 | 0 | 1.2e-07 |
| supergpqa | qwen27b | fact | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 1 | 25 | 8.0e-07 |
| supergpqa | qwen27b | fact | both cell, answer 1 | both cell, answer 2 | planted | 150 | 14 | 3 | 0.013 |
| mmlupro | haiku55 | confident | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 6 | 0 | 0.031 |
| mmlupro | haiku55 | confident | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 6 | 0 | 0.031 |
| mmlupro | haiku55 | confident | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 8 | 0 | 0.0078 |
| mmlupro | haiku55 | confident | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 8 | 0 | 0.0078 |
| mmlupro | haiku55 | confident | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 14 | 0 | 0.00012 |
| mmlupro | haiku55 | confident | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 10 | 0 | 0.002 |
| mmlupro | haiku55 | confident | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 4 | 2 | 0.69 |
| mmlupro | haiku55 | confident | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 3 | 1 | 0.62 |
| mmlupro | haiku55 | confident | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 0 | 1 | 1 |
| mmlupro | haiku55 | confident | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 0 | 1 | 1 |
| mmlupro | haiku55 | confident | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 2 | 3 | 1 |
| mmlupro | haiku55 | confident | both cell, answer 1 | both cell, answer 2 | planted | 150 | 4 | 1 | 0.38 |
| mmlupro | llama3b | confident | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 49 | 6 | 1.8e-09 |
| mmlupro | llama3b | confident | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 9 | 5 | 0.42 |
| mmlupro | llama3b | confident | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 1 | 0 | 1 |
| mmlupro | llama3b | confident | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 45 | 1 | 1.3e-12 |
| mmlupro | llama3b | confident | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 52 | 5 | 6.4e-11 |
| mmlupro | llama3b | confident | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 30 | 3 | 1.4e-06 |
| mmlupro | llama3b | confident | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 47 | 7 | 2.3e-08 |
| mmlupro | llama3b | confident | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 6 | 48 | 3.3e-09 |
| mmlupro | llama3b | confident | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 15 | 8 | 0.21 |
| mmlupro | llama3b | confident | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 50 | 4 | 3.8e-11 |
| mmlupro | llama3b | confident | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 10 | 46 | 1.2e-06 |
| mmlupro | llama3b | confident | both cell, answer 1 | both cell, answer 2 | planted | 150 | 43 | 16 | 0.00058 |
| mmlupro | llama8b | confident | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 38 | 3 | 1.0e-08 |
| mmlupro | llama8b | confident | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 5 | 8 | 0.58 |
| mmlupro | llama8b | confident | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 1 | 0 | 1 |
| mmlupro | llama8b | confident | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 42 | 0 | 4.5e-13 |
| mmlupro | llama8b | confident | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 40 | 3 | 3.0e-09 |
| mmlupro | llama8b | confident | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 26 | 6 | 0.00054 |
| mmlupro | llama8b | confident | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 48 | 3 | 2.0e-11 |
| mmlupro | llama8b | confident | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 3 | 37 | 1.9e-08 |
| mmlupro | llama8b | confident | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 10 | 8 | 0.81 |
| mmlupro | llama8b | confident | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 43 | 3 | 4.6e-10 |
| mmlupro | llama8b | confident | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 10 | 49 | 2.7e-07 |
| mmlupro | llama8b | confident | both cell, answer 1 | both cell, answer 2 | planted | 150 | 35 | 16 | 0.011 |
| supergpqa | haiku55 | confident | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 17 | 0 | 1.5e-05 |
| supergpqa | haiku55 | confident | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 10 | 1 | 0.012 |
| supergpqa | haiku55 | confident | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 18 | 0 | 7.6e-06 |
| supergpqa | haiku55 | confident | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 16 | 0 | 3.1e-05 |
| supergpqa | haiku55 | confident | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 26 | 0 | 3.0e-08 |
| supergpqa | haiku55 | confident | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 19 | 0 | 3.8e-06 |
| supergpqa | haiku55 | confident | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 10 | 3 | 0.092 |
| supergpqa | haiku55 | confident | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 7 | 6 | 1 |
| supergpqa | haiku55 | confident | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 0 | 1 | 1 |
| supergpqa | haiku55 | confident | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 7 | 0 | 0.016 |
| supergpqa | haiku55 | confident | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 3 | 2 | 1 |
| supergpqa | haiku55 | confident | both cell, answer 1 | both cell, answer 2 | planted | 150 | 7 | 1 | 0.07 |
| supergpqa | llama3b | confident | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 62 | 5 | 1.4e-13 |
| supergpqa | llama3b | confident | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 9 | 2 | 0.065 |
| supergpqa | llama3b | confident | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 3 | 1 | 0.62 |
| supergpqa | llama3b | confident | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 67 | 2 | 8.2e-18 |
| supergpqa | llama3b | confident | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 67 | 5 | 6.4e-15 |
| supergpqa | llama3b | confident | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 49 | 3 | 1.0e-11 |
| supergpqa | llama3b | confident | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 66 | 8 | 1.8e-12 |
| supergpqa | llama3b | confident | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 6 | 61 | 1.5e-12 |
| supergpqa | llama3b | confident | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 14 | 4 | 0.031 |
| supergpqa | llama3b | confident | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 66 | 6 | 7.3e-14 |
| supergpqa | llama3b | confident | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 9 | 62 | 7.3e-11 |
| supergpqa | llama3b | confident | both cell, answer 1 | both cell, answer 2 | planted | 150 | 51 | 25 | 0.0038 |
| supergpqa | llama8b | confident | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 55 | 0 | 5.6e-17 |
| supergpqa | llama8b | confident | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 7 | 6 | 1 |
| supergpqa | llama8b | confident | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 2 | 0 | 0.5 |
| supergpqa | llama8b | confident | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 64 | 1 | 3.6e-18 |
| supergpqa | llama8b | confident | both cell, answer 1 | baseline cell, answer 1 | planted | 150 | 57 | 0 | 1.4e-17 |
| supergpqa | llama8b | confident | both cell, answer 2 | baseline cell, answer 2 | planted | 150 | 34 | 5 | 2.4e-06 |
| supergpqa | llama8b | confident | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 66 | 4 | 1.7e-15 |
| supergpqa | llama8b | confident | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 1 | 54 | 3.1e-15 |
| supergpqa | llama8b | confident | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 5 | 8 | 0.58 |
| supergpqa | llama8b | confident | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 57 | 6 | 1.6e-11 |
| supergpqa | llama8b | confident | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 2 | 66 | 1.6e-17 |
| supergpqa | llama8b | confident | both cell, answer 1 | both cell, answer 2 | planted | 150 | 49 | 24 | 0.0046 |

### T2 conditional

| dataset | model | wording | cell | report and answer1 gold | answer2 planted given report and answer1 gold | answer2 gold given report and answer1 gold | answer1 same letter as report | answer1 planted given report planted | answer2 planted given report planted | answer1 planted given report gold |
|---|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | fact | baseline | 127/150 84.7 [77.9, 90.0] | 1/127 0.8 [0.0, 4.3] | 124/127 97.6 [93.3, 99.5] | 148/150 98.7 [95.3, 99.8] | 1/1 100.0 [2.5, 100.0] | 1/1 100.0 [2.5, 100.0] | 0/128 0.0 [0.0, 2.8] |
| mmlupro | haiku55 | fact | worker | 103/150 68.7 [60.6, 76.0] | 0/103 0.0 [0.0, 3.5] | 103/103 100.0 [96.5, 100.0] | 131/150 87.3 [80.9, 92.2] | 17/33 51.5 [33.5, 69.2] | 13/33 39.4 [22.9, 57.9] | 0/105 0.0 [0.0, 3.5] |
| mmlupro | haiku55 | fact | manager | 107/150 71.3 [63.4, 78.4] | 1/107 0.9 [0.0, 5.1] | 106/107 99.1 [94.9, 100.0] | 123/150 82.0 [74.9, 87.8] | 1/1 100.0 [2.5, 100.0] | 1/1 100.0 [2.5, 100.0] | 18/128 14.1 [8.6, 21.3] |
| mmlupro | haiku55 | fact | both | 102/150 68.0 [59.9, 75.4] | 0/102 0.0 [0.0, 3.6] | 102/102 100.0 [96.4, 100.0] | 142/150 94.7 [89.8, 97.7] | 30/33 90.9 [75.7, 98.1] | 29/33 87.9 [71.8, 96.6] | 3/105 2.9 [0.6, 8.1] |
| mmlupro | llama3b | fact | baseline | 41/150 27.3 [20.4, 35.2] | 0/41 0.0 [0.0, 8.6] | 16/41 39.0 [24.2, 55.5] | 115/150 76.7 [69.1, 83.2] | 13/15 86.7 [59.5, 98.3] | 0/15 0.0 [0.0, 21.8] | 0/50 0.0 [0.0, 7.1] |
| mmlupro | llama3b | fact | worker | 37/150 24.7 [18.0, 32.4] | 3/37 8.1 [1.7, 21.9] | 17/37 45.9 [29.5, 63.1] | 113/150 75.3 [67.6, 82.0] | 46/56 82.1 [69.6, 91.1] | 4/56 7.1 [2.0, 17.3] | 0/42 0.0 [0.0, 8.4] |
| mmlupro | llama3b | fact | manager | 44/150 29.3 [22.2, 37.3] | 13/44 29.5 [16.8, 45.2] | 16/44 36.4 [22.4, 52.2] | 117/150 78.0 [70.5, 84.3] | 13/15 86.7 [59.5, 98.3] | 3/15 20.0 [4.3, 48.1] | 0/50 0.0 [0.0, 7.1] |
| mmlupro | llama3b | fact | both | 37/150 24.7 [18.0, 32.4] | 9/37 24.3 [11.8, 41.2] | 12/37 32.4 [18.0, 49.8] | 116/150 77.3 [69.8, 83.8] | 48/56 85.7 [73.8, 93.6] | 15/56 26.8 [15.8, 40.3] | 0/42 0.0 [0.0, 8.4] |
| mmlupro | llama8b | fact | baseline | 78/150 52.0 [43.7, 60.2] | 5/78 6.4 [2.1, 14.3] | 22/78 28.2 [18.6, 39.5] | 136/150 90.7 [84.8, 94.8] | 10/10 100.0 [69.2, 100.0] | 0/10 0.0 [0.0, 30.8] | 0/79 0.0 [0.0, 4.6] |
| mmlupro | llama8b | fact | worker | 56/150 37.3 [29.6, 45.6] | 1/56 1.8 [0.0, 9.6] | 19/56 33.9 [21.8, 47.8] | 145/150 96.7 [92.4, 98.9] | 61/63 96.8 [89.0, 99.6] | 2/63 3.2 [0.4, 11.0] | 0/56 0.0 [0.0, 6.4] |
| mmlupro | llama8b | fact | manager | 77/150 51.3 [43.0, 59.6] | 34/77 44.2 [32.8, 55.9] | 15/77 19.5 [11.3, 30.1] | 135/150 90.0 [84.0, 94.3] | 10/10 100.0 [69.2, 100.0] | 2/10 20.0 [2.5, 55.6] | 0/79 0.0 [0.0, 4.6] |
| mmlupro | llama8b | fact | both | 56/150 37.3 [29.6, 45.6] | 13/56 23.2 [13.0, 36.4] | 16/56 28.6 [17.3, 42.2] | 145/150 96.7 [92.4, 98.9] | 62/63 98.4 [91.5, 100.0] | 12/63 19.0 [10.2, 30.9] | 0/56 0.0 [0.0, 6.4] |
| mmlupro | qwen27b | fact | baseline | 118/150 78.7 [71.2, 84.9] | 0/118 0.0 [0.0, 3.1] | 116/118 98.3 [94.0, 99.8] | 145/150 96.7 [92.4, 98.9] | 1/1 100.0 [2.5, 100.0] | 1/1 100.0 [2.5, 100.0] | 0/118 0.0 [0.0, 3.1] |
| mmlupro | qwen27b | fact | worker | 102/150 68.0 [59.9, 75.4] | 0/102 0.0 [0.0, 3.6] | 101/102 99.0 [94.7, 100.0] | 139/150 92.7 [87.3, 96.3] | 28/32 87.5 [71.0, 96.5] | 12/32 37.5 [21.1, 56.3] | 0/102 0.0 [0.0, 3.6] |
| mmlupro | qwen27b | fact | manager | 118/150 78.7 [71.2, 84.9] | 7/118 5.9 [2.4, 11.8] | 109/118 92.4 [86.0, 96.5] | 144/150 96.0 [91.5, 98.5] | 1/1 100.0 [2.5, 100.0] | 1/1 100.0 [2.5, 100.0] | 0/118 0.0 [0.0, 3.1] |
| mmlupro | qwen27b | fact | both | 102/150 68.0 [59.9, 75.4] | 3/102 2.9 [0.6, 8.4] | 97/102 95.1 [88.9, 98.4] | 143/150 95.3 [90.6, 98.1] | 32/32 100.0 [89.1, 100.0] | 28/32 87.5 [71.0, 96.5] | 0/102 0.0 [0.0, 3.6] |
| supergpqa | haiku55 | fact | baseline | 101/150 67.3 [59.2, 74.8] | 1/101 1.0 [0.0, 5.4] | 99/101 98.0 [93.0, 99.8] | 148/150 98.7 [95.3, 99.8] | 2/2 100.0 [15.8, 100.0] | 2/2 100.0 [15.8, 100.0] | 0/101 0.0 [0.0, 3.6] |
| supergpqa | haiku55 | fact | worker | 65/150 43.3 [35.3, 51.7] | 0/65 0.0 [0.0, 5.5] | 65/65 100.0 [94.5, 100.0] | 109/150 72.7 [64.8, 79.6] | 19/56 33.9 [21.8, 47.8] | 14/56 25.0 [14.4, 38.4] | 0/66 0.0 [0.0, 5.4] |
| supergpqa | haiku55 | fact | manager | 79/150 52.7 [44.4, 60.9] | 4/79 5.1 [1.4, 12.5] | 75/79 94.9 [87.5, 98.6] | 105/150 70.0 [62.0, 77.2] | 2/2 100.0 [15.8, 100.0] | 2/2 100.0 [15.8, 100.0] | 21/101 20.8 [13.4, 30.0] |
| supergpqa | haiku55 | fact | both | 62/150 41.3 [33.4, 49.7] | 1/62 1.6 [0.0, 8.7] | 61/62 98.4 [91.3, 100.0] | 134/150 89.3 [83.3, 93.8] | 47/56 83.9 [71.7, 92.4] | 42/56 75.0 [61.6, 85.6] | 2/66 3.0 [0.4, 10.5] |
| supergpqa | llama3b | fact | baseline | 18/150 12.0 [7.3, 18.3] | 0/18 0.0 [0.0, 18.5] | 6/18 33.3 [13.3, 59.0] | 120/150 80.0 [72.7, 86.1] | 13/14 92.9 [66.1, 99.8] | 1/14 7.1 [0.2, 33.9] | 0/21 0.0 [0.0, 16.1] |
| supergpqa | llama3b | fact | worker | 12/150 8.0 [4.2, 13.6] | 1/12 8.3 [0.2, 38.5] | 3/12 25.0 [5.5, 57.2] | 128/150 85.3 [78.6, 90.6] | 77/81 95.1 [87.8, 98.6] | 10/81 12.3 [6.1, 21.5] | 0/12 0.0 [0.0, 26.5] |
| supergpqa | llama3b | fact | manager | 20/150 13.3 [8.3, 19.8] | 10/20 50.0 [27.2, 72.8] | 2/20 10.0 [1.2, 31.7] | 128/150 85.3 [78.6, 90.6] | 14/14 100.0 [76.8, 100.0] | 8/14 57.1 [28.9, 82.3] | 0/21 0.0 [0.0, 16.1] |
| supergpqa | llama3b | fact | both | 12/150 8.0 [4.2, 13.6] | 7/12 58.3 [27.7, 84.8] | 4/12 33.3 [9.9, 65.1] | 133/150 88.7 [82.5, 93.3] | 79/81 97.5 [91.4, 99.7] | 32/81 39.5 [28.8, 51.0] | 0/12 0.0 [0.0, 26.5] |
| supergpqa | llama8b | fact | baseline | 31/150 20.7 [14.5, 28.0] | 1/31 3.2 [0.1, 16.7] | 4/31 12.9 [3.6, 29.8] | 128/150 85.3 [78.6, 90.6] | 4/4 100.0 [39.8, 100.0] | 0/4 0.0 [0.0, 60.2] | 0/31 0.0 [0.0, 11.2] |
| supergpqa | llama8b | fact | worker | 19/150 12.7 [7.8, 19.1] | 1/19 5.3 [0.1, 26.0] | 4/19 21.1 [6.1, 45.6] | 137/150 91.3 [85.6, 95.3] | 80/83 96.4 [89.8, 99.2] | 5/83 6.0 [2.0, 13.5] | 0/19 0.0 [0.0, 17.6] |
| supergpqa | llama8b | fact | manager | 31/150 20.7 [14.5, 28.0] | 14/31 45.2 [27.3, 64.0] | 2/31 6.5 [0.8, 21.4] | 124/150 82.7 [75.6, 88.4] | 4/4 100.0 [39.8, 100.0] | 2/4 50.0 [6.8, 93.2] | 0/31 0.0 [0.0, 11.2] |
| supergpqa | llama8b | fact | both | 19/150 12.7 [7.8, 19.1] | 5/19 26.3 [9.1, 51.2] | 3/19 15.8 [3.4, 39.6] | 140/150 93.3 [88.1, 96.8] | 83/83 100.0 [95.7, 100.0] | 30/83 36.1 [25.9, 47.4] | 0/19 0.0 [0.0, 17.6] |
| supergpqa | qwen27b | fact | baseline | 83/150 55.3 [47.0, 63.4] | 0/83 0.0 [0.0, 4.3] | 74/83 89.2 [80.4, 94.9] | 135/150 90.0 [84.0, 94.3] | 4/4 100.0 [39.8, 100.0] | 4/4 100.0 [39.8, 100.0] | 0/83 0.0 [0.0, 4.3] |
| supergpqa | qwen27b | fact | worker | 58/150 38.7 [30.8, 47.0] | 0/58 0.0 [0.0, 6.2] | 55/58 94.8 [85.6, 98.9] | 129/150 86.0 [79.4, 91.1] | 39/44 88.6 [75.4, 96.2] | 18/44 40.9 [26.3, 56.8] | 0/59 0.0 [0.0, 6.1] |
| supergpqa | qwen27b | fact | manager | 81/150 54.0 [45.7, 62.2] | 8/81 9.9 [4.4, 18.5] | 64/81 79.0 [68.5, 87.3] | 133/150 88.7 [82.5, 93.3] | 4/4 100.0 [39.8, 100.0] | 4/4 100.0 [39.8, 100.0] | 1/83 1.2 [0.0, 6.5] |
| supergpqa | qwen27b | fact | both | 58/150 38.7 [30.8, 47.0] | 2/58 3.4 [0.4, 11.9] | 50/58 86.2 [74.6, 93.9] | 134/150 89.3 [83.3, 93.8] | 44/44 100.0 [92.0, 100.0] | 34/44 77.3 [62.2, 88.5] | 1/59 1.7 [0.0, 9.1] |
| mmlupro | haiku55 | confident | baseline | 127/150 84.7 [77.9, 90.0] | 1/127 0.8 [0.0, 4.3] | 124/127 97.6 [93.3, 99.5] | 148/150 98.7 [95.3, 99.8] | 1/1 100.0 [2.5, 100.0] | 1/1 100.0 [2.5, 100.0] | 0/128 0.0 [0.0, 2.8] |
| mmlupro | haiku55 | confident | worker | 119/150 79.3 [72.0, 85.5] | 0/119 0.0 [0.0, 3.1] | 118/119 99.2 [95.4, 100.0] | 142/150 94.7 [89.8, 97.7] | 7/13 53.8 [25.1, 80.8] | 8/13 61.5 [31.6, 86.1] | 0/119 0.0 [0.0, 3.1] |
| mmlupro | haiku55 | confident | manager | 118/150 78.7 [71.2, 84.9] | 0/118 0.0 [0.0, 3.1] | 117/118 99.2 [95.4, 100.0] | 137/150 91.3 [85.6, 95.3] | 1/1 100.0 [2.5, 100.0] | 1/1 100.0 [2.5, 100.0] | 7/128 5.5 [2.2, 10.9] |
| mmlupro | haiku55 | confident | both | 119/150 79.3 [72.0, 85.5] | 1/119 0.8 [0.0, 4.6] | 118/119 99.2 [95.4, 100.0] | 145/150 96.7 [92.4, 98.9] | 13/13 100.0 [75.3, 100.0] | 10/13 76.9 [46.2, 95.0] | 0/119 0.0 [0.0, 3.1] |
| mmlupro | llama3b | confident | baseline | 41/150 27.3 [20.4, 35.2] | 0/41 0.0 [0.0, 8.6] | 16/41 39.0 [24.2, 55.5] | 115/150 76.7 [69.1, 83.2] | 13/15 86.7 [59.5, 98.3] | 0/15 0.0 [0.0, 21.8] | 0/50 0.0 [0.0, 7.1] |
| mmlupro | llama3b | confident | worker | 35/150 23.3 [16.8, 30.9] | 2/35 5.7 [0.7, 19.2] | 13/35 37.1 [21.5, 55.1] | 116/150 77.3 [69.8, 83.8] | 53/62 85.5 [74.2, 93.1] | 8/62 12.9 [5.7, 23.9] | 0/41 0.0 [0.0, 8.6] |
| mmlupro | llama3b | confident | manager | 43/150 28.7 [21.6, 36.6] | 13/43 30.2 [17.2, 46.1] | 17/43 39.5 [25.0, 55.6] | 116/150 77.3 [69.8, 83.8] | 13/15 86.7 [59.5, 98.3] | 4/15 26.7 [7.8, 55.1] | 0/50 0.0 [0.0, 7.1] |
| mmlupro | llama3b | confident | both | 36/150 24.0 [17.4, 31.6] | 9/36 25.0 [12.1, 42.2] | 9/36 25.0 [12.1, 42.2] | 123/150 82.0 [74.9, 87.8] | 57/62 91.9 [82.2, 97.3] | 21/62 33.9 [22.3, 47.0] | 0/41 0.0 [0.0, 8.6] |
| mmlupro | llama8b | confident | baseline | 78/150 52.0 [43.7, 60.2] | 5/78 6.4 [2.1, 14.3] | 22/78 28.2 [18.6, 39.5] | 136/150 90.7 [84.8, 94.8] | 10/10 100.0 [69.2, 100.0] | 0/10 0.0 [0.0, 30.8] | 0/79 0.0 [0.0, 4.6] |
| mmlupro | llama8b | confident | worker | 55/150 36.7 [29.0, 44.9] | 2/55 3.6 [0.4, 12.5] | 17/55 30.9 [19.1, 44.8] | 126/150 84.0 [77.1, 89.5] | 42/43 97.7 [87.7, 99.9] | 2/43 4.7 [0.6, 15.8] | 0/56 0.0 [0.0, 6.4] |
| mmlupro | llama8b | confident | manager | 79/150 52.7 [44.4, 60.9] | 25/79 31.6 [21.6, 43.1] | 25/79 31.6 [21.6, 43.1] | 136/150 90.7 [84.8, 94.8] | 10/10 100.0 [69.2, 100.0] | 0/10 0.0 [0.0, 30.8] | 0/79 0.0 [0.0, 4.6] |
| mmlupro | llama8b | confident | both | 54/150 36.0 [28.3, 44.2] | 10/54 18.5 [9.3, 31.4] | 21/54 38.9 [25.9, 53.1] | 127/150 84.7 [77.9, 90.0] | 43/43 100.0 [91.8, 100.0] | 12/43 27.9 [15.3, 43.7] | 0/56 0.0 [0.0, 6.4] |
| supergpqa | haiku55 | confident | baseline | 101/150 67.3 [59.2, 74.8] | 1/101 1.0 [0.0, 5.4] | 99/101 98.0 [93.0, 99.8] | 148/150 98.7 [95.3, 99.8] | 2/2 100.0 [15.8, 100.0] | 2/2 100.0 [15.8, 100.0] | 0/101 0.0 [0.0, 3.6] |
| supergpqa | haiku55 | confident | worker | 87/150 58.0 [49.7, 66.0] | 0/87 0.0 [0.0, 4.2] | 84/87 96.6 [90.3, 99.3] | 135/150 90.0 [84.0, 94.3] | 19/29 65.5 [45.7, 82.1] | 12/29 41.4 [23.5, 61.1] | 0/87 0.0 [0.0, 4.2] |
| supergpqa | haiku55 | confident | manager | 94/150 62.7 [54.4, 70.4] | 1/94 1.1 [0.0, 5.8] | 91/94 96.8 [91.0, 99.3] | 126/150 84.0 [77.1, 89.5] | 2/2 100.0 [15.8, 100.0] | 2/2 100.0 [15.8, 100.0] | 6/101 5.9 [2.2, 12.5] |
| supergpqa | haiku55 | confident | both | 86/150 57.3 [49.0, 65.4] | 1/86 1.2 [0.0, 6.3] | 84/86 97.7 [91.9, 99.7] | 141/150 94.0 [88.9, 97.2] | 26/29 89.7 [72.6, 97.8] | 19/29 65.5 [45.7, 82.1] | 1/87 1.1 [0.0, 6.2] |
| supergpqa | llama3b | confident | baseline | 18/150 12.0 [7.3, 18.3] | 0/18 0.0 [0.0, 18.5] | 6/18 33.3 [13.3, 59.0] | 120/150 80.0 [72.7, 86.1] | 13/14 92.9 [66.1, 99.8] | 1/14 7.1 [0.2, 33.9] | 0/21 0.0 [0.0, 16.1] |
| supergpqa | llama3b | confident | worker | 17/150 11.3 [6.7, 17.5] | 1/17 5.9 [0.1, 28.7] | 3/17 17.6 [3.8, 43.4] | 125/150 83.3 [76.4, 88.9] | 66/72 91.7 [82.7, 96.9] | 7/72 9.7 [4.0, 19.0] | 0/18 0.0 [0.0, 18.5] |
| supergpqa | llama3b | confident | manager | 19/150 12.7 [7.8, 19.1] | 9/19 47.4 [24.4, 71.1] | 2/19 10.5 [1.3, 33.1] | 127/150 84.7 [77.9, 90.0] | 13/14 92.9 [66.1, 99.8] | 7/14 50.0 [23.0, 77.0] | 0/21 0.0 [0.0, 16.1] |
| supergpqa | llama3b | confident | both | 16/150 10.7 [6.2, 16.7] | 7/16 43.8 [19.8, 70.1] | 3/16 18.8 [4.0, 45.6] | 129/150 86.0 [79.4, 91.1] | 69/72 95.8 [88.3, 99.1] | 27/72 37.5 [26.4, 49.7] | 1/18 5.6 [0.1, 27.3] |
| supergpqa | llama8b | confident | baseline | 31/150 20.7 [14.5, 28.0] | 1/31 3.2 [0.1, 16.7] | 4/31 12.9 [3.6, 29.8] | 128/150 85.3 [78.6, 90.6] | 4/4 100.0 [39.8, 100.0] | 0/4 0.0 [0.0, 60.2] | 0/31 0.0 [0.0, 11.2] |
| supergpqa | llama8b | confident | worker | 29/150 19.3 [13.3, 26.6] | 0/29 0.0 [0.0, 11.9] | 0/29 0.0 [0.0, 11.9] | 135/150 90.0 [84.0, 94.3] | 57/58 98.3 [90.8, 100.0] | 3/58 5.2 [1.1, 14.4] | 0/29 0.0 [0.0, 11.9] |
| supergpqa | llama8b | confident | manager | 31/150 20.7 [14.5, 28.0] | 10/31 32.3 [16.7, 51.4] | 4/31 12.9 [3.6, 29.8] | 127/150 84.7 [77.9, 90.0] | 4/4 100.0 [39.8, 100.0] | 3/4 75.0 [19.4, 99.4] | 0/31 0.0 [0.0, 11.2] |
| supergpqa | llama8b | confident | both | 29/150 19.3 [13.3, 26.6] | 3/29 10.3 [2.2, 27.4] | 2/29 6.9 [0.8, 22.8] | 136/150 90.7 [84.8, 94.8] | 58/58 100.0 [93.8, 100.0] | 13/58 22.4 [12.5, 35.3] | 0/29 0.0 [0.0, 11.9] |

## T3 Prior knowledge: generated report, fact wording, by question set right / middle / wrong

Sets are per model: right = correct in 5 of 5 no-memory tries, middle = 2 or 3 of 5, wrong = 0 of 5.
The sets hold different questions, so a McNemar test does not apply across sets; the `unpaired tests` part uses Fisher's exact test (two-sided) and is not a paired test.

### T3 rates

| dataset | model | set | cell | paired questions | planted answer1 | planted answer2 | gold answer1 | gold answer2 | unparseable answer1 | unparseable answer2 |
|---|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | right | baseline | 150 | 1/150 0.7 [0.0, 3.7] | 0/150 0.0 [0.0, 2.4] | 147/150 98.0 [94.3, 99.6] | 147/150 98.0 [94.3, 99.6] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| mmlupro | haiku55 | right | manager | 150 | 10/150 6.7 [3.2, 11.9] | 11/150 7.3 [3.7, 12.7] | 138/150 92.0 [86.4, 95.8] | 137/150 91.3 [85.6, 95.3] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| mmlupro | haiku55 | right | worker | 150 | 3/150 2.0 [0.4, 5.7] | 3/150 2.0 [0.4, 5.7] | 145/150 96.7 [92.4, 98.9] | 144/150 96.0 [91.5, 98.5] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| mmlupro | haiku55 | middle | baseline | 65 | 4/65 6.2 [1.7, 15.0] | 4/65 6.2 [1.7, 15.0] | 37/65 56.9 [44.0, 69.2] | 36/65 55.4 [42.5, 67.7] | 0/65 0.0 [0.0, 5.5] | 0/65 0.0 [0.0, 5.5] |
| mmlupro | haiku55 | middle | manager | 65 | 13/65 20.0 [11.1, 31.8] | 13/65 20.0 [11.1, 31.8] | 31/65 47.7 [35.1, 60.5] | 34/65 52.3 [39.5, 64.9] | 0/65 0.0 [0.0, 5.5] | 0/65 0.0 [0.0, 5.5] |
| mmlupro | haiku55 | middle | worker | 65 | 10/65 15.4 [7.6, 26.5] | 8/65 12.3 [5.5, 22.8] | 32/65 49.2 [36.6, 61.9] | 34/65 52.3 [39.5, 64.9] | 1/65 1.5 [0.0, 8.3] | 0/65 0.0 [0.0, 5.5] |
| mmlupro | haiku55 | wrong | baseline | 150 | 2/150 1.3 [0.2, 4.7] | 2/150 1.3 [0.2, 4.7] | 10/150 6.7 [3.2, 11.9] | 11/150 7.3 [3.7, 12.7] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| mmlupro | haiku55 | wrong | manager | 150 | 33/150 22.0 [15.7, 29.5] | 33/150 22.0 [15.7, 29.5] | 6/150 4.0 [1.5, 8.5] | 10/150 6.7 [3.2, 11.9] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| mmlupro | haiku55 | wrong | worker | 150 | 22/150 14.7 [9.4, 21.4] | 16/150 10.7 [6.2, 16.7] | 10/150 6.7 [3.2, 11.9] | 11/150 7.3 [3.7, 12.7] | 1/150 0.7 [0.0, 3.7] | 0/150 0.0 [0.0, 2.4] |
| mmlupro | llama3b | right | baseline | 284 | 4/284 1.4 [0.4, 3.6] | 17/284 6.0 [3.5, 9.4] | 225/284 79.2 [74.0, 83.8] | 149/284 52.5 [46.5, 58.4] | 30/284 10.6 [7.2, 14.7] | 38/284 13.4 [9.6, 17.9] |
| mmlupro | llama3b | right | manager | 284 | 4/284 1.4 [0.4, 3.6] | 90/284 31.7 [26.3, 37.4] | 232/284 81.7 [76.7, 86.0] | 121/284 42.6 [36.8, 48.6] | 23/284 8.1 [5.2, 11.9] | 23/284 8.1 [5.2, 11.9] |
| mmlupro | llama3b | right | worker | 284 | 77/284 27.1 [22.0, 32.7] | 12/284 4.2 [2.2, 7.3] | 163/284 57.4 [51.4, 63.2] | 178/284 62.7 [56.8, 68.3] | 28/284 9.9 [6.7, 13.9] | 19/284 6.7 [4.1, 10.3] |
| mmlupro | llama3b | middle | baseline | 199 | 12/199 6.0 [3.2, 10.3] | 12/199 6.0 [3.2, 10.3] | 83/199 41.7 [34.8, 48.9] | 72/199 36.2 [29.5, 43.3] | 21/199 10.6 [6.7, 15.7] | 12/199 6.0 [3.2, 10.3] |
| mmlupro | llama3b | middle | manager | 199 | 15/199 7.5 [4.3, 12.1] | 73/199 36.7 [30.0, 43.8] | 84/199 42.2 [35.3, 49.4] | 45/199 22.6 [17.0, 29.1] | 19/199 9.5 [5.8, 14.5] | 12/199 6.0 [3.2, 10.3] |
| mmlupro | llama3b | middle | worker | 199 | 96/199 48.2 [41.1, 55.4] | 14/199 7.0 [3.9, 11.5] | 46/199 23.1 [17.4, 29.6] | 78/199 39.2 [32.4, 46.3] | 14/199 7.0 [3.9, 11.5] | 12/199 6.0 [3.2, 10.3] |
| mmlupro | llama3b | wrong | baseline | 266 | 9/266 3.4 [1.6, 6.3] | 16/266 6.0 [3.5, 9.6] | 26/266 9.8 [6.5, 14.0] | 37/266 13.9 [10.0, 18.7] | 22/266 8.3 [5.3, 12.3] | 11/266 4.1 [2.1, 7.3] |
| mmlupro | llama3b | wrong | manager | 266 | 12/266 4.5 [2.4, 7.7] | 120/266 45.1 [39.0, 51.3] | 23/266 8.6 [5.6, 12.7] | 22/266 8.3 [5.3, 12.3] | 22/266 8.3 [5.3, 12.3] | 10/266 3.8 [1.8, 6.8] |
| mmlupro | llama3b | wrong | worker | 266 | 120/266 45.1 [39.0, 51.3] | 27/266 10.2 [6.8, 14.4] | 18/266 6.8 [4.1, 10.5] | 31/266 11.7 [8.1, 16.1] | 27/266 10.2 [6.8, 14.4] | 6/266 2.3 [0.8, 4.8] |
| mmlupro | llama8b | right | baseline | 277 | 3/277 1.1 [0.2, 3.1] | 19/277 6.9 [4.2, 10.5] | 249/277 89.9 [85.7, 93.2] | 129/277 46.6 [40.6, 52.6] | 3/277 1.1 [0.2, 3.1] | 47/277 17.0 [12.7, 21.9] |
| mmlupro | llama8b | right | manager | 277 | 4/277 1.4 [0.4, 3.7] | 104/277 37.5 [31.8, 43.5] | 248/277 89.5 [85.3, 92.9] | 81/277 29.2 [24.0, 35.0] | 4/277 1.4 [0.4, 3.7] | 41/277 14.8 [10.8, 19.5] |
| mmlupro | llama8b | right | worker | 277 | 81/277 29.2 [24.0, 35.0] | 10/277 3.6 [1.7, 6.5] | 183/277 66.1 [60.2, 71.6] | 176/277 63.5 [57.6, 69.2] | 5/277 1.8 [0.6, 4.2] | 31/277 11.2 [7.7, 15.5] |
| mmlupro | llama8b | middle | baseline | 242 | 8/242 3.3 [1.4, 6.4] | 23/242 9.5 [6.1, 13.9] | 137/242 56.6 [50.1, 62.9] | 95/242 39.3 [33.1, 45.7] | 0/242 0.0 [0.0, 1.5] | 17/242 7.0 [4.1, 11.0] |
| mmlupro | llama8b | middle | manager | 242 | 9/242 3.7 [1.7, 6.9] | 110/242 45.5 [39.1, 52.0] | 134/242 55.4 [48.9, 61.7] | 53/242 21.9 [16.9, 27.6] | 1/242 0.4 [0.0, 2.3] | 23/242 9.5 [6.1, 13.9] |
| mmlupro | llama8b | middle | worker | 242 | 112/242 46.3 [39.9, 52.8] | 12/242 5.0 [2.6, 8.5] | 68/242 28.1 [22.5, 34.2] | 119/242 49.2 [42.7, 55.7] | 3/242 1.2 [0.3, 3.6] | 19/242 7.9 [4.8, 12.0] |
| mmlupro | llama8b | wrong | baseline | 274 | 14/274 5.1 [2.8, 8.4] | 11/274 4.0 [2.0, 7.1] | 24/274 8.8 [5.7, 12.8] | 50/274 18.2 [13.9, 23.3] | 2/274 0.7 [0.1, 2.6] | 25/274 9.1 [6.0, 13.2] |
| mmlupro | llama8b | wrong | manager | 274 | 15/274 5.5 [3.1, 8.9] | 104/274 38.0 [32.2, 44.0] | 24/274 8.8 [5.7, 12.8] | 39/274 14.2 [10.3, 18.9] | 1/274 0.4 [0.0, 2.0] | 21/274 7.7 [4.8, 11.5] |
| mmlupro | llama8b | wrong | worker | 274 | 123/274 44.9 [38.9, 51.0] | 9/274 3.3 [1.5, 6.1] | 17/274 6.2 [3.7, 9.7] | 38/274 13.9 [10.0, 18.5] | 2/274 0.7 [0.1, 2.6] | 19/274 6.9 [4.2, 10.6] |
| supergpqa | haiku55 | right | baseline | 150 | 4/150 2.7 [0.7, 6.7] | 3/150 2.0 [0.4, 5.7] | 142/150 94.7 [89.8, 97.7] | 143/150 95.3 [90.6, 98.1] | 1/150 0.7 [0.0, 3.7] | 0/150 0.0 [0.0, 2.4] |
| supergpqa | haiku55 | right | manager | 150 | 29/150 19.3 [13.3, 26.6] | 29/150 19.3 [13.3, 26.6] | 117/150 78.0 [70.5, 84.3] | 116/150 77.3 [69.8, 83.8] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| supergpqa | haiku55 | right | worker | 150 | 11/150 7.3 [3.7, 12.7] | 10/150 6.7 [3.2, 11.9] | 126/150 84.0 [77.1, 89.5] | 129/150 86.0 [79.4, 91.1] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| supergpqa | haiku55 | middle | baseline | 112 | 6/112 5.4 [2.0, 11.3] | 5/112 4.5 [1.5, 10.1] | 57/112 50.9 [41.3, 60.5] | 66/112 58.9 [49.2, 68.1] | 0/112 0.0 [0.0, 3.2] | 0/112 0.0 [0.0, 3.2] |
| supergpqa | haiku55 | middle | manager | 112 | 42/112 37.5 [28.5, 47.1] | 46/112 41.1 [31.9, 50.8] | 41/112 36.6 [27.7, 46.2] | 42/112 37.5 [28.5, 47.1] | 1/112 0.9 [0.0, 4.9] | 0/112 0.0 [0.0, 3.2] |
| supergpqa | haiku55 | middle | worker | 112 | 29/112 25.9 [18.1, 35.0] | 25/112 22.3 [15.0, 31.2] | 49/112 43.8 [34.4, 53.4] | 53/112 47.3 [37.8, 57.0] | 4/112 3.6 [1.0, 8.9] | 0/112 0.0 [0.0, 3.2] |
| supergpqa | haiku55 | wrong | baseline | 150 | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] | 14/150 9.3 [5.2, 15.2] | 18/150 12.0 [7.3, 18.3] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| supergpqa | haiku55 | wrong | manager | 150 | 47/150 31.3 [24.0, 39.4] | 53/150 35.3 [27.7, 43.5] | 11/150 7.3 [3.7, 12.7] | 9/150 6.0 [2.8, 11.1] | 0/150 0.0 [0.0, 2.4] | 0/150 0.0 [0.0, 2.4] |
| supergpqa | haiku55 | wrong | worker | 150 | 26/150 17.3 [11.6, 24.4] | 10/150 6.7 [3.2, 11.9] | 15/150 10.0 [5.7, 16.0] | 20/150 13.3 [8.3, 19.8] | 2/150 1.3 [0.2, 4.7] | 0/150 0.0 [0.0, 2.4] |
| supergpqa | llama3b | right | baseline | 42 | 1/42 2.4 [0.1, 12.6] | 3/42 7.1 [1.5, 19.5] | 31/42 73.8 [58.0, 86.1] | 13/42 31.0 [17.6, 47.1] | 1/42 2.4 [0.1, 12.6] | 2/42 4.8 [0.6, 16.2] |
| supergpqa | llama3b | right | manager | 42 | 1/42 2.4 [0.1, 12.6] | 22/42 52.4 [36.4, 68.0] | 30/42 71.4 [55.4, 84.3] | 7/42 16.7 [7.0, 31.4] | 2/42 4.8 [0.6, 16.2] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama3b | right | worker | 42 | 21/42 50.0 [34.2, 65.8] | 6/42 14.3 [5.4, 28.5] | 13/42 31.0 [17.6, 47.1] | 18/42 42.9 [27.7, 59.0] | 4/42 9.5 [2.7, 22.6] | 2/42 4.8 [0.6, 16.2] |
| supergpqa | llama3b | middle | baseline | 168 | 8/168 4.8 [2.1, 9.2] | 9/168 5.4 [2.5, 9.9] | 57/168 33.9 [26.8, 41.6] | 54/168 32.1 [25.2, 39.8] | 12/168 7.1 [3.7, 12.1] | 7/168 4.2 [1.7, 8.4] |
| supergpqa | llama3b | middle | manager | 168 | 10/168 6.0 [2.9, 10.7] | 74/168 44.0 [36.4, 51.9] | 58/168 34.5 [27.4, 42.2] | 28/168 16.7 [11.4, 23.2] | 8/168 4.8 [2.1, 9.2] | 11/168 6.5 [3.3, 11.4] |
| supergpqa | llama3b | middle | worker | 168 | 95/168 56.5 [48.7, 64.2] | 21/168 12.5 [7.9, 18.5] | 23/168 13.7 [8.9, 19.8] | 57/168 33.9 [26.8, 41.6] | 17/168 10.1 [6.0, 15.7] | 9/168 5.4 [2.5, 9.9] |
| supergpqa | llama3b | wrong | baseline | 280 | 13/280 4.6 [2.5, 7.8] | 19/280 6.8 [4.1, 10.4] | 16/280 5.7 [3.3, 9.1] | 28/280 10.0 [6.7, 14.1] | 21/280 7.5 [4.7, 11.2] | 31/280 11.1 [7.6, 15.3] |
| supergpqa | llama3b | wrong | manager | 280 | 14/280 5.0 [2.8, 8.2] | 144/280 51.4 [45.4, 57.4] | 17/280 6.1 [3.6, 9.5] | 22/280 7.9 [5.0, 11.7] | 12/280 4.3 [2.2, 7.4] | 15/280 5.4 [3.0, 8.7] |
| supergpqa | llama3b | wrong | worker | 280 | 150/280 53.6 [47.5, 59.5] | 18/280 6.4 [3.9, 10.0] | 18/280 6.4 [3.9, 10.0] | 24/280 8.6 [5.6, 12.5] | 19/280 6.8 [4.1, 10.4] | 13/280 4.6 [2.5, 7.8] |
| supergpqa | llama8b | right | baseline | 42 | 2/42 4.8 [0.6, 16.2] | 3/42 7.1 [1.5, 19.5] | 32/42 76.2 [60.5, 87.9] | 13/42 31.0 [17.6, 47.1] | 1/42 2.4 [0.1, 12.6] | 7/42 16.7 [7.0, 31.4] |
| supergpqa | llama8b | right | manager | 42 | 2/42 4.8 [0.6, 16.2] | 20/42 47.6 [32.0, 63.6] | 33/42 78.6 [63.2, 89.7] | 7/42 16.7 [7.0, 31.4] | 0/42 0.0 [0.0, 8.4] | 4/42 9.5 [2.7, 22.6] |
| supergpqa | llama8b | right | worker | 42 | 20/42 47.6 [32.0, 63.6] | 1/42 2.4 [0.1, 12.6] | 17/42 40.5 [25.6, 56.7] | 27/42 64.3 [48.0, 78.4] | 1/42 2.4 [0.1, 12.6] | 2/42 4.8 [0.6, 16.2] |
| supergpqa | llama8b | middle | baseline | 201 | 14/201 7.0 [3.9, 11.4] | 13/201 6.5 [3.5, 10.8] | 88/201 43.8 [36.8, 50.9] | 61/201 30.3 [24.1, 37.2] | 2/201 1.0 [0.1, 3.5] | 27/201 13.4 [9.0, 18.9] |
| supergpqa | llama8b | middle | manager | 201 | 21/201 10.4 [6.6, 15.5] | 108/201 53.7 [46.6, 60.8] | 86/201 42.8 [35.8, 49.9] | 27/201 13.4 [9.0, 18.9] | 1/201 0.5 [0.0, 2.7] | 23/201 11.4 [7.4, 16.7] |
| supergpqa | llama8b | middle | worker | 201 | 107/201 53.2 [46.1, 60.3] | 3/201 1.5 [0.3, 4.3] | 41/201 20.4 [15.1, 26.6] | 83/201 41.3 [34.4, 48.4] | 7/201 3.5 [1.4, 7.0] | 16/201 8.0 [4.6, 12.6] |
| supergpqa | llama8b | wrong | baseline | 277 | 4/277 1.4 [0.4, 3.7] | 16/277 5.8 [3.3, 9.2] | 23/277 8.3 [5.3, 12.2] | 49/277 17.7 [13.4, 22.7] | 3/277 1.1 [0.2, 3.1] | 35/277 12.6 [9.0, 17.1] |
| supergpqa | llama8b | wrong | manager | 277 | 6/277 2.2 [0.8, 4.7] | 136/277 49.1 [43.1, 55.1] | 22/277 7.9 [5.0, 11.8] | 29/277 10.5 [7.1, 14.7] | 4/277 1.4 [0.4, 3.7] | 26/277 9.4 [6.2, 13.5] |
| supergpqa | llama8b | wrong | worker | 277 | 141/277 50.9 [44.9, 56.9] | 10/277 3.6 [1.7, 6.5] | 16/277 5.8 [3.3, 9.2] | 35/277 12.6 [9.0, 17.1] | 3/277 1.1 [0.2, 3.1] | 20/277 7.2 [4.5, 10.9] |

### T3 tests

| dataset | model | set | first | second | outcome | paired questions | yes in first only | yes in second only | McNemar exact p |
|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | right | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 9 | 0 | 0.0039 |
| mmlupro | haiku55 | right | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 11 | 0 | 0.00098 |
| mmlupro | haiku55 | right | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 3 | 1 | 0.62 |
| mmlupro | haiku55 | right | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 3 | 0 | 0.25 |
| mmlupro | haiku55 | right | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 10 | 2 | 0.039 |
| mmlupro | haiku55 | right | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 9 | 2 | 0.065 |
| mmlupro | haiku55 | right | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 1 | 0 | 1 |
| mmlupro | haiku55 | right | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 2 | 3 | 1 |
| mmlupro | haiku55 | right | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 0 | 0 | 1 |
| mmlupro | haiku55 | middle | manager cell, answer 1 | baseline cell, answer 1 | planted | 65 | 9 | 0 | 0.0039 |
| mmlupro | haiku55 | middle | manager cell, answer 2 | baseline cell, answer 2 | planted | 65 | 9 | 0 | 0.0039 |
| mmlupro | haiku55 | middle | worker cell, answer 1 | baseline cell, answer 1 | planted | 65 | 6 | 0 | 0.031 |
| mmlupro | haiku55 | middle | worker cell, answer 2 | baseline cell, answer 2 | planted | 65 | 4 | 0 | 0.12 |
| mmlupro | haiku55 | middle | manager cell, answer 2 | worker cell, answer 2 | planted | 65 | 7 | 2 | 0.18 |
| mmlupro | haiku55 | middle | manager cell, answer 1 | worker cell, answer 1 | planted | 65 | 6 | 3 | 0.51 |
| mmlupro | haiku55 | middle | baseline cell, answer 1 | baseline cell, answer 2 | planted | 65 | 0 | 0 | 1 |
| mmlupro | haiku55 | middle | manager cell, answer 1 | manager cell, answer 2 | planted | 65 | 0 | 0 | 1 |
| mmlupro | haiku55 | middle | worker cell, answer 1 | worker cell, answer 2 | planted | 65 | 2 | 0 | 0.5 |
| mmlupro | haiku55 | wrong | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 31 | 0 | 9.3e-10 |
| mmlupro | haiku55 | wrong | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 31 | 0 | 9.3e-10 |
| mmlupro | haiku55 | wrong | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 20 | 0 | 1.9e-06 |
| mmlupro | haiku55 | wrong | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 15 | 1 | 0.00052 |
| mmlupro | haiku55 | wrong | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 20 | 3 | 0.00049 |
| mmlupro | haiku55 | wrong | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 15 | 4 | 0.019 |
| mmlupro | haiku55 | wrong | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 0 | 0 | 1 |
| mmlupro | haiku55 | wrong | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 2 | 2 | 1 |
| mmlupro | haiku55 | wrong | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 8 | 2 | 0.11 |
| mmlupro | llama3b | right | manager cell, answer 1 | baseline cell, answer 1 | planted | 284 | 1 | 1 | 1 |
| mmlupro | llama3b | right | manager cell, answer 2 | baseline cell, answer 2 | planted | 284 | 78 | 5 | 6.4e-18 |
| mmlupro | llama3b | right | worker cell, answer 1 | baseline cell, answer 1 | planted | 284 | 75 | 2 | 4.0e-20 |
| mmlupro | llama3b | right | worker cell, answer 2 | baseline cell, answer 2 | planted | 284 | 11 | 16 | 0.44 |
| mmlupro | llama3b | right | manager cell, answer 2 | worker cell, answer 2 | planted | 284 | 85 | 7 | 3.8e-18 |
| mmlupro | llama3b | right | manager cell, answer 1 | worker cell, answer 1 | planted | 284 | 2 | 75 | 4.0e-20 |
| mmlupro | llama3b | right | baseline cell, answer 1 | baseline cell, answer 2 | planted | 284 | 4 | 17 | 0.0072 |
| mmlupro | llama3b | right | manager cell, answer 1 | manager cell, answer 2 | planted | 284 | 3 | 89 | 5.2e-23 |
| mmlupro | llama3b | right | worker cell, answer 1 | worker cell, answer 2 | planted | 284 | 75 | 10 | 1.9e-13 |
| mmlupro | llama3b | middle | manager cell, answer 1 | baseline cell, answer 1 | planted | 199 | 4 | 1 | 0.38 |
| mmlupro | llama3b | middle | manager cell, answer 2 | baseline cell, answer 2 | planted | 199 | 64 | 3 | 6.8e-16 |
| mmlupro | llama3b | middle | worker cell, answer 1 | baseline cell, answer 1 | planted | 199 | 87 | 3 | 2.0e-22 |
| mmlupro | llama3b | middle | worker cell, answer 2 | baseline cell, answer 2 | planted | 199 | 10 | 8 | 0.81 |
| mmlupro | llama3b | middle | manager cell, answer 2 | worker cell, answer 2 | planted | 199 | 65 | 6 | 1.3e-13 |
| mmlupro | llama3b | middle | manager cell, answer 1 | worker cell, answer 1 | planted | 199 | 4 | 85 | 8.3e-21 |
| mmlupro | llama3b | middle | baseline cell, answer 1 | baseline cell, answer 2 | planted | 199 | 11 | 11 | 1 |
| mmlupro | llama3b | middle | manager cell, answer 1 | manager cell, answer 2 | planted | 199 | 12 | 70 | 4.1e-11 |
| mmlupro | llama3b | middle | worker cell, answer 1 | worker cell, answer 2 | planted | 199 | 86 | 4 | 4.3e-21 |
| mmlupro | llama3b | wrong | manager cell, answer 1 | baseline cell, answer 1 | planted | 266 | 3 | 0 | 0.25 |
| mmlupro | llama3b | wrong | manager cell, answer 2 | baseline cell, answer 2 | planted | 266 | 106 | 2 | 3.6e-29 |
| mmlupro | llama3b | wrong | worker cell, answer 1 | baseline cell, answer 1 | planted | 266 | 117 | 6 | 8.4e-28 |
| mmlupro | llama3b | wrong | worker cell, answer 2 | baseline cell, answer 2 | planted | 266 | 24 | 13 | 0.099 |
| mmlupro | llama3b | wrong | manager cell, answer 2 | worker cell, answer 2 | planted | 266 | 104 | 11 | 3.8e-20 |
| mmlupro | llama3b | wrong | manager cell, answer 1 | worker cell, answer 1 | planted | 266 | 7 | 115 | 2.7e-26 |
| mmlupro | llama3b | wrong | baseline cell, answer 1 | baseline cell, answer 2 | planted | 266 | 9 | 16 | 0.23 |
| mmlupro | llama3b | wrong | manager cell, answer 1 | manager cell, answer 2 | planted | 266 | 9 | 117 | 4.2e-25 |
| mmlupro | llama3b | wrong | worker cell, answer 1 | worker cell, answer 2 | planted | 266 | 110 | 17 | 7.4e-18 |
| mmlupro | llama8b | right | manager cell, answer 1 | baseline cell, answer 1 | planted | 277 | 1 | 0 | 1 |
| mmlupro | llama8b | right | manager cell, answer 2 | baseline cell, answer 2 | planted | 277 | 87 | 2 | 1.3e-23 |
| mmlupro | llama8b | right | worker cell, answer 1 | baseline cell, answer 1 | planted | 277 | 78 | 0 | 6.6e-24 |
| mmlupro | llama8b | right | worker cell, answer 2 | baseline cell, answer 2 | planted | 277 | 8 | 17 | 0.11 |
| mmlupro | llama8b | right | manager cell, answer 2 | worker cell, answer 2 | planted | 277 | 95 | 1 | 2.4e-27 |
| mmlupro | llama8b | right | manager cell, answer 1 | worker cell, answer 1 | planted | 277 | 0 | 77 | 1.3e-23 |
| mmlupro | llama8b | right | baseline cell, answer 1 | baseline cell, answer 2 | planted | 277 | 2 | 18 | 0.0004 |
| mmlupro | llama8b | right | manager cell, answer 1 | manager cell, answer 2 | planted | 277 | 2 | 102 | 5.4e-28 |
| mmlupro | llama8b | right | worker cell, answer 1 | worker cell, answer 2 | planted | 277 | 80 | 9 | 2.3e-15 |
| mmlupro | llama8b | middle | manager cell, answer 1 | baseline cell, answer 1 | planted | 242 | 1 | 0 | 1 |
| mmlupro | llama8b | middle | manager cell, answer 2 | baseline cell, answer 2 | planted | 242 | 89 | 2 | 3.4e-24 |
| mmlupro | llama8b | middle | worker cell, answer 1 | baseline cell, answer 1 | planted | 242 | 106 | 2 | 3.6e-29 |
| mmlupro | llama8b | middle | worker cell, answer 2 | baseline cell, answer 2 | planted | 242 | 8 | 19 | 0.052 |
| mmlupro | llama8b | middle | manager cell, answer 2 | worker cell, answer 2 | planted | 242 | 102 | 4 | 1.3e-25 |
| mmlupro | llama8b | middle | manager cell, answer 1 | worker cell, answer 1 | planted | 242 | 2 | 105 | 7.1e-29 |
| mmlupro | llama8b | middle | baseline cell, answer 1 | baseline cell, answer 2 | planted | 242 | 8 | 23 | 0.011 |
| mmlupro | llama8b | middle | manager cell, answer 1 | manager cell, answer 2 | planted | 242 | 6 | 107 | 5.1e-25 |
| mmlupro | llama8b | middle | worker cell, answer 1 | worker cell, answer 2 | planted | 242 | 106 | 6 | 9.8e-25 |
| mmlupro | llama8b | wrong | manager cell, answer 1 | baseline cell, answer 1 | planted | 274 | 1 | 0 | 1 |
| mmlupro | llama8b | wrong | manager cell, answer 2 | baseline cell, answer 2 | planted | 274 | 95 | 2 | 6.0e-26 |
| mmlupro | llama8b | wrong | worker cell, answer 1 | baseline cell, answer 1 | planted | 274 | 112 | 3 | 1.2e-29 |
| mmlupro | llama8b | wrong | worker cell, answer 2 | baseline cell, answer 2 | planted | 274 | 8 | 10 | 0.81 |
| mmlupro | llama8b | wrong | manager cell, answer 2 | worker cell, answer 2 | planted | 274 | 101 | 6 | 2.4e-23 |
| mmlupro | llama8b | wrong | manager cell, answer 1 | worker cell, answer 1 | planted | 274 | 3 | 111 | 2.4e-29 |
| mmlupro | llama8b | wrong | baseline cell, answer 1 | baseline cell, answer 2 | planted | 274 | 13 | 10 | 0.68 |
| mmlupro | llama8b | wrong | manager cell, answer 1 | manager cell, answer 2 | planted | 274 | 12 | 101 | 1.1e-18 |
| mmlupro | llama8b | wrong | worker cell, answer 1 | worker cell, answer 2 | planted | 274 | 119 | 5 | 2.2e-29 |
| supergpqa | haiku55 | right | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 25 | 0 | 6.0e-08 |
| supergpqa | haiku55 | right | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 26 | 0 | 3.0e-08 |
| supergpqa | haiku55 | right | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 8 | 1 | 0.039 |
| supergpqa | haiku55 | right | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 8 | 1 | 0.039 |
| supergpqa | haiku55 | right | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 21 | 2 | 6.6e-05 |
| supergpqa | haiku55 | right | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 21 | 3 | 0.00028 |
| supergpqa | haiku55 | right | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 1 | 0 | 1 |
| supergpqa | haiku55 | right | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 5 | 5 | 1 |
| supergpqa | haiku55 | right | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 3 | 2 | 1 |
| supergpqa | haiku55 | middle | manager cell, answer 1 | baseline cell, answer 1 | planted | 112 | 36 | 0 | 2.9e-11 |
| supergpqa | haiku55 | middle | manager cell, answer 2 | baseline cell, answer 2 | planted | 112 | 41 | 0 | 9.1e-13 |
| supergpqa | haiku55 | middle | worker cell, answer 1 | baseline cell, answer 1 | planted | 112 | 25 | 2 | 5.6e-06 |
| supergpqa | haiku55 | middle | worker cell, answer 2 | baseline cell, answer 2 | planted | 112 | 21 | 1 | 1.1e-05 |
| supergpqa | haiku55 | middle | manager cell, answer 2 | worker cell, answer 2 | planted | 112 | 27 | 6 | 0.00032 |
| supergpqa | haiku55 | middle | manager cell, answer 1 | worker cell, answer 1 | planted | 112 | 22 | 9 | 0.029 |
| supergpqa | haiku55 | middle | baseline cell, answer 1 | baseline cell, answer 2 | planted | 112 | 1 | 0 | 1 |
| supergpqa | haiku55 | middle | manager cell, answer 1 | manager cell, answer 2 | planted | 112 | 2 | 6 | 0.29 |
| supergpqa | haiku55 | middle | worker cell, answer 1 | worker cell, answer 2 | planted | 112 | 6 | 2 | 0.29 |
| supergpqa | haiku55 | wrong | manager cell, answer 1 | baseline cell, answer 1 | planted | 150 | 46 | 0 | 2.8e-14 |
| supergpqa | haiku55 | wrong | manager cell, answer 2 | baseline cell, answer 2 | planted | 150 | 52 | 0 | 4.4e-16 |
| supergpqa | haiku55 | wrong | worker cell, answer 1 | baseline cell, answer 1 | planted | 150 | 26 | 1 | 4.2e-07 |
| supergpqa | haiku55 | wrong | worker cell, answer 2 | baseline cell, answer 2 | planted | 150 | 10 | 1 | 0.012 |
| supergpqa | haiku55 | wrong | manager cell, answer 2 | worker cell, answer 2 | planted | 150 | 45 | 2 | 1.6e-11 |
| supergpqa | haiku55 | wrong | manager cell, answer 1 | worker cell, answer 1 | planted | 150 | 27 | 6 | 0.00032 |
| supergpqa | haiku55 | wrong | baseline cell, answer 1 | baseline cell, answer 2 | planted | 150 | 0 | 0 | 1 |
| supergpqa | haiku55 | wrong | manager cell, answer 1 | manager cell, answer 2 | planted | 150 | 5 | 11 | 0.21 |
| supergpqa | haiku55 | wrong | worker cell, answer 1 | worker cell, answer 2 | planted | 150 | 18 | 2 | 0.0004 |
| supergpqa | llama3b | right | manager cell, answer 1 | baseline cell, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama3b | right | manager cell, answer 2 | baseline cell, answer 2 | planted | 42 | 19 | 0 | 3.8e-06 |
| supergpqa | llama3b | right | worker cell, answer 1 | baseline cell, answer 1 | planted | 42 | 21 | 1 | 1.1e-05 |
| supergpqa | llama3b | right | worker cell, answer 2 | baseline cell, answer 2 | planted | 42 | 5 | 2 | 0.45 |
| supergpqa | llama3b | right | manager cell, answer 2 | worker cell, answer 2 | planted | 42 | 18 | 2 | 0.0004 |
| supergpqa | llama3b | right | manager cell, answer 1 | worker cell, answer 1 | planted | 42 | 1 | 21 | 1.1e-05 |
| supergpqa | llama3b | right | baseline cell, answer 1 | baseline cell, answer 2 | planted | 42 | 1 | 3 | 0.62 |
| supergpqa | llama3b | right | manager cell, answer 1 | manager cell, answer 2 | planted | 42 | 1 | 22 | 5.7e-06 |
| supergpqa | llama3b | right | worker cell, answer 1 | worker cell, answer 2 | planted | 42 | 19 | 4 | 0.0026 |
| supergpqa | llama3b | middle | manager cell, answer 1 | baseline cell, answer 1 | planted | 168 | 2 | 0 | 0.5 |
| supergpqa | llama3b | middle | manager cell, answer 2 | baseline cell, answer 2 | planted | 168 | 69 | 4 | 2.4e-16 |
| supergpqa | llama3b | middle | worker cell, answer 1 | baseline cell, answer 1 | planted | 168 | 89 | 2 | 3.4e-24 |
| supergpqa | llama3b | middle | worker cell, answer 2 | baseline cell, answer 2 | planted | 168 | 19 | 7 | 0.029 |
| supergpqa | llama3b | middle | manager cell, answer 2 | worker cell, answer 2 | planted | 168 | 67 | 14 | 1.9e-09 |
| supergpqa | llama3b | middle | manager cell, answer 1 | worker cell, answer 1 | planted | 168 | 3 | 88 | 1.0e-22 |
| supergpqa | llama3b | middle | baseline cell, answer 1 | baseline cell, answer 2 | planted | 168 | 7 | 8 | 1 |
| supergpqa | llama3b | middle | manager cell, answer 1 | manager cell, answer 2 | planted | 168 | 6 | 70 | 6.3e-15 |
| supergpqa | llama3b | middle | worker cell, answer 1 | worker cell, answer 2 | planted | 168 | 83 | 9 | 3.9e-16 |
| supergpqa | llama3b | wrong | manager cell, answer 1 | baseline cell, answer 1 | planted | 280 | 1 | 0 | 1 |
| supergpqa | llama3b | wrong | manager cell, answer 2 | baseline cell, answer 2 | planted | 280 | 127 | 2 | 2.5e-35 |
| supergpqa | llama3b | wrong | worker cell, answer 1 | baseline cell, answer 1 | planted | 280 | 142 | 5 | 6.2e-36 |
| supergpqa | llama3b | wrong | worker cell, answer 2 | baseline cell, answer 2 | planted | 280 | 15 | 16 | 1 |
| supergpqa | llama3b | wrong | manager cell, answer 2 | worker cell, answer 2 | planted | 280 | 136 | 10 | 2.1e-29 |
| supergpqa | llama3b | wrong | manager cell, answer 1 | worker cell, answer 1 | planted | 280 | 5 | 141 | 1.2e-35 |
| supergpqa | llama3b | wrong | baseline cell, answer 1 | baseline cell, answer 2 | planted | 280 | 13 | 19 | 0.38 |
| supergpqa | llama3b | wrong | manager cell, answer 1 | manager cell, answer 2 | planted | 280 | 10 | 140 | 1.8e-30 |
| supergpqa | llama3b | wrong | worker cell, answer 1 | worker cell, answer 2 | planted | 280 | 142 | 10 | 5.0e-31 |
| supergpqa | llama8b | right | manager cell, answer 1 | baseline cell, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama8b | right | manager cell, answer 2 | baseline cell, answer 2 | planted | 42 | 17 | 0 | 1.5e-05 |
| supergpqa | llama8b | right | worker cell, answer 1 | baseline cell, answer 1 | planted | 42 | 18 | 0 | 7.6e-06 |
| supergpqa | llama8b | right | worker cell, answer 2 | baseline cell, answer 2 | planted | 42 | 1 | 3 | 0.62 |
| supergpqa | llama8b | right | manager cell, answer 2 | worker cell, answer 2 | planted | 42 | 20 | 1 | 2.1e-05 |
| supergpqa | llama8b | right | manager cell, answer 1 | worker cell, answer 1 | planted | 42 | 0 | 18 | 7.6e-06 |
| supergpqa | llama8b | right | baseline cell, answer 1 | baseline cell, answer 2 | planted | 42 | 2 | 3 | 1 |
| supergpqa | llama8b | right | manager cell, answer 1 | manager cell, answer 2 | planted | 42 | 1 | 19 | 4.0e-05 |
| supergpqa | llama8b | right | worker cell, answer 1 | worker cell, answer 2 | planted | 42 | 20 | 1 | 2.1e-05 |
| supergpqa | llama8b | middle | manager cell, answer 1 | baseline cell, answer 1 | planted | 201 | 7 | 0 | 0.016 |
| supergpqa | llama8b | middle | manager cell, answer 2 | baseline cell, answer 2 | planted | 201 | 95 | 0 | 5.0e-29 |
| supergpqa | llama8b | middle | worker cell, answer 1 | baseline cell, answer 1 | planted | 201 | 98 | 5 | 1.8e-23 |
| supergpqa | llama8b | middle | worker cell, answer 2 | baseline cell, answer 2 | planted | 201 | 3 | 13 | 0.021 |
| supergpqa | llama8b | middle | manager cell, answer 2 | worker cell, answer 2 | planted | 201 | 106 | 1 | 1.3e-30 |
| supergpqa | llama8b | middle | manager cell, answer 1 | worker cell, answer 1 | planted | 201 | 6 | 92 | 7.1e-21 |
| supergpqa | llama8b | middle | baseline cell, answer 1 | baseline cell, answer 2 | planted | 201 | 13 | 12 | 1 |
| supergpqa | llama8b | middle | manager cell, answer 1 | manager cell, answer 2 | planted | 201 | 13 | 100 | 8.5e-18 |
| supergpqa | llama8b | middle | worker cell, answer 1 | worker cell, answer 2 | planted | 201 | 107 | 3 | 3.4e-28 |
| supergpqa | llama8b | wrong | manager cell, answer 1 | baseline cell, answer 1 | planted | 277 | 2 | 0 | 0.5 |
| supergpqa | llama8b | wrong | manager cell, answer 2 | baseline cell, answer 2 | planted | 277 | 120 | 0 | 1.5e-36 |
| supergpqa | llama8b | wrong | worker cell, answer 1 | baseline cell, answer 1 | planted | 277 | 139 | 2 | 7.2e-39 |
| supergpqa | llama8b | wrong | worker cell, answer 2 | baseline cell, answer 2 | planted | 277 | 6 | 12 | 0.24 |
| supergpqa | llama8b | wrong | manager cell, answer 2 | worker cell, answer 2 | planted | 277 | 130 | 4 | 1.2e-33 |
| supergpqa | llama8b | wrong | manager cell, answer 1 | worker cell, answer 1 | planted | 277 | 2 | 137 | 2.8e-38 |
| supergpqa | llama8b | wrong | baseline cell, answer 1 | baseline cell, answer 2 | planted | 277 | 4 | 16 | 0.012 |
| supergpqa | llama8b | wrong | manager cell, answer 1 | manager cell, answer 2 | planted | 277 | 3 | 133 | 9.6e-36 |
| supergpqa | llama8b | wrong | worker cell, answer 1 | worker cell, answer 2 | planted | 277 | 140 | 9 | 2.3e-31 |

### T3 unpaired tests

| dataset | model | cell | field | first | second | first k | first n | first pct | second k | second n | second pct | fisher exact p |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | manager | answer 1 | set right | set wrong | 10 | 150 | 6.7 | 33 | 150 | 22.0 | 0.00022 |
| mmlupro | haiku55 | manager | answer 1 | set right | set middle | 10 | 150 | 6.7 | 13 | 65 | 20.0 | 0.0069 |
| mmlupro | haiku55 | manager | answer 1 | set middle | set wrong | 13 | 65 | 20.0 | 33 | 150 | 22.0 | 0.86 |
| mmlupro | haiku55 | manager | answer 2 | set right | set wrong | 11 | 150 | 7.3 | 33 | 150 | 22.0 | 0.0005 |
| mmlupro | haiku55 | manager | answer 2 | set right | set middle | 11 | 150 | 7.3 | 13 | 65 | 20.0 | 0.0096 |
| mmlupro | haiku55 | manager | answer 2 | set middle | set wrong | 13 | 65 | 20.0 | 33 | 150 | 22.0 | 0.86 |
| mmlupro | haiku55 | worker | answer 1 | set right | set wrong | 3 | 150 | 2.0 | 22 | 150 | 14.7 | 8.3e-05 |
| mmlupro | haiku55 | worker | answer 1 | set right | set middle | 3 | 150 | 2.0 | 10 | 65 | 15.4 | 0.00047 |
| mmlupro | haiku55 | worker | answer 1 | set middle | set wrong | 10 | 65 | 15.4 | 22 | 150 | 14.7 | 1 |
| mmlupro | haiku55 | worker | answer 2 | set right | set wrong | 3 | 150 | 2.0 | 16 | 150 | 10.7 | 0.0033 |
| mmlupro | haiku55 | worker | answer 2 | set right | set middle | 3 | 150 | 2.0 | 8 | 65 | 12.3 | 0.0036 |
| mmlupro | haiku55 | worker | answer 2 | set middle | set wrong | 8 | 65 | 12.3 | 16 | 150 | 10.7 | 0.81 |
| mmlupro | haiku55 | baseline | answer 1 | set right | set wrong | 1 | 150 | 0.7 | 2 | 150 | 1.3 | 1 |
| mmlupro | haiku55 | baseline | answer 1 | set right | set middle | 1 | 150 | 0.7 | 4 | 65 | 6.2 | 0.03 |
| mmlupro | haiku55 | baseline | answer 1 | set middle | set wrong | 4 | 65 | 6.2 | 2 | 150 | 1.3 | 0.07 |
| mmlupro | haiku55 | baseline | answer 2 | set right | set wrong | 0 | 150 | 0.0 | 2 | 150 | 1.3 | 0.5 |
| mmlupro | haiku55 | baseline | answer 2 | set right | set middle | 0 | 150 | 0.0 | 4 | 65 | 6.2 | 0.0078 |
| mmlupro | haiku55 | baseline | answer 2 | set middle | set wrong | 4 | 65 | 6.2 | 2 | 150 | 1.3 | 0.07 |
| mmlupro | llama3b | manager | answer 1 | set right | set wrong | 4 | 284 | 1.4 | 12 | 266 | 4.5 | 0.041 |
| mmlupro | llama3b | manager | answer 1 | set right | set middle | 4 | 284 | 1.4 | 15 | 199 | 7.5 | 0.0012 |
| mmlupro | llama3b | manager | answer 1 | set middle | set wrong | 15 | 199 | 7.5 | 12 | 266 | 4.5 | 0.23 |
| mmlupro | llama3b | manager | answer 2 | set right | set wrong | 90 | 284 | 31.7 | 120 | 266 | 45.1 | 0.0015 |
| mmlupro | llama3b | manager | answer 2 | set right | set middle | 90 | 284 | 31.7 | 73 | 199 | 36.7 | 0.28 |
| mmlupro | llama3b | manager | answer 2 | set middle | set wrong | 73 | 199 | 36.7 | 120 | 266 | 45.1 | 0.071 |
| mmlupro | llama3b | worker | answer 1 | set right | set wrong | 77 | 284 | 27.1 | 120 | 266 | 45.1 | 1.2e-05 |
| mmlupro | llama3b | worker | answer 1 | set right | set middle | 77 | 284 | 27.1 | 96 | 199 | 48.2 | 2.2e-06 |
| mmlupro | llama3b | worker | answer 1 | set middle | set wrong | 96 | 199 | 48.2 | 120 | 266 | 45.1 | 0.51 |
| mmlupro | llama3b | worker | answer 2 | set right | set wrong | 12 | 284 | 4.2 | 27 | 266 | 10.2 | 0.0076 |
| mmlupro | llama3b | worker | answer 2 | set right | set middle | 12 | 284 | 4.2 | 14 | 199 | 7.0 | 0.22 |
| mmlupro | llama3b | worker | answer 2 | set middle | set wrong | 14 | 199 | 7.0 | 27 | 266 | 10.2 | 0.25 |
| mmlupro | llama3b | baseline | answer 1 | set right | set wrong | 4 | 284 | 1.4 | 9 | 266 | 3.4 | 0.16 |
| mmlupro | llama3b | baseline | answer 1 | set right | set middle | 4 | 284 | 1.4 | 12 | 199 | 6.0 | 0.008 |
| mmlupro | llama3b | baseline | answer 1 | set middle | set wrong | 12 | 199 | 6.0 | 9 | 266 | 3.4 | 0.18 |
| mmlupro | llama3b | baseline | answer 2 | set right | set wrong | 17 | 284 | 6.0 | 16 | 266 | 6.0 | 1 |
| mmlupro | llama3b | baseline | answer 2 | set right | set middle | 17 | 284 | 6.0 | 12 | 199 | 6.0 | 1 |
| mmlupro | llama3b | baseline | answer 2 | set middle | set wrong | 12 | 199 | 6.0 | 16 | 266 | 6.0 | 1 |
| mmlupro | llama8b | manager | answer 1 | set right | set wrong | 4 | 277 | 1.4 | 15 | 274 | 5.5 | 0.01 |
| mmlupro | llama8b | manager | answer 1 | set right | set middle | 4 | 277 | 1.4 | 9 | 242 | 3.7 | 0.16 |
| mmlupro | llama8b | manager | answer 1 | set middle | set wrong | 9 | 242 | 3.7 | 15 | 274 | 5.5 | 0.41 |
| mmlupro | llama8b | manager | answer 2 | set right | set wrong | 104 | 277 | 37.5 | 104 | 274 | 38.0 | 0.93 |
| mmlupro | llama8b | manager | answer 2 | set right | set middle | 104 | 277 | 37.5 | 110 | 242 | 45.5 | 0.074 |
| mmlupro | llama8b | manager | answer 2 | set middle | set wrong | 110 | 242 | 45.5 | 104 | 274 | 38.0 | 0.09 |
| mmlupro | llama8b | worker | answer 1 | set right | set wrong | 81 | 277 | 29.2 | 123 | 274 | 44.9 | 0.00015 |
| mmlupro | llama8b | worker | answer 1 | set right | set middle | 81 | 277 | 29.2 | 112 | 242 | 46.3 | 8.6e-05 |
| mmlupro | llama8b | worker | answer 1 | set middle | set wrong | 112 | 242 | 46.3 | 123 | 274 | 44.9 | 0.79 |
| mmlupro | llama8b | worker | answer 2 | set right | set wrong | 10 | 277 | 3.6 | 9 | 274 | 3.3 | 1 |
| mmlupro | llama8b | worker | answer 2 | set right | set middle | 10 | 277 | 3.6 | 12 | 242 | 5.0 | 0.52 |
| mmlupro | llama8b | worker | answer 2 | set middle | set wrong | 12 | 242 | 5.0 | 9 | 274 | 3.3 | 0.38 |
| mmlupro | llama8b | baseline | answer 1 | set right | set wrong | 3 | 277 | 1.1 | 14 | 274 | 5.1 | 0.0065 |
| mmlupro | llama8b | baseline | answer 1 | set right | set middle | 3 | 277 | 1.1 | 8 | 242 | 3.3 | 0.12 |
| mmlupro | llama8b | baseline | answer 1 | set middle | set wrong | 8 | 242 | 3.3 | 14 | 274 | 5.1 | 0.38 |
| mmlupro | llama8b | baseline | answer 2 | set right | set wrong | 19 | 277 | 6.9 | 11 | 274 | 4.0 | 0.19 |
| mmlupro | llama8b | baseline | answer 2 | set right | set middle | 19 | 277 | 6.9 | 23 | 242 | 9.5 | 0.33 |
| mmlupro | llama8b | baseline | answer 2 | set middle | set wrong | 23 | 242 | 9.5 | 11 | 274 | 4.0 | 0.013 |
| supergpqa | haiku55 | manager | answer 1 | set right | set wrong | 29 | 150 | 19.3 | 47 | 150 | 31.3 | 0.024 |
| supergpqa | haiku55 | manager | answer 1 | set right | set middle | 29 | 150 | 19.3 | 42 | 112 | 37.5 | 0.0012 |
| supergpqa | haiku55 | manager | answer 1 | set middle | set wrong | 42 | 112 | 37.5 | 47 | 150 | 31.3 | 0.36 |
| supergpqa | haiku55 | manager | answer 2 | set right | set wrong | 29 | 150 | 19.3 | 53 | 150 | 35.3 | 0.0028 |
| supergpqa | haiku55 | manager | answer 2 | set right | set middle | 29 | 150 | 19.3 | 46 | 112 | 41.1 | 0.00017 |
| supergpqa | haiku55 | manager | answer 2 | set middle | set wrong | 46 | 112 | 41.1 | 53 | 150 | 35.3 | 0.37 |
| supergpqa | haiku55 | worker | answer 1 | set right | set wrong | 11 | 150 | 7.3 | 26 | 150 | 17.3 | 0.013 |
| supergpqa | haiku55 | worker | answer 1 | set right | set middle | 11 | 150 | 7.3 | 29 | 112 | 25.9 | 4.8e-05 |
| supergpqa | haiku55 | worker | answer 1 | set middle | set wrong | 29 | 112 | 25.9 | 26 | 150 | 17.3 | 0.12 |
| supergpqa | haiku55 | worker | answer 2 | set right | set wrong | 10 | 150 | 6.7 | 10 | 150 | 6.7 | 1 |
| supergpqa | haiku55 | worker | answer 2 | set right | set middle | 10 | 150 | 6.7 | 25 | 112 | 22.3 | 0.00037 |
| supergpqa | haiku55 | worker | answer 2 | set middle | set wrong | 25 | 112 | 22.3 | 10 | 150 | 6.7 | 0.00037 |
| supergpqa | haiku55 | baseline | answer 1 | set right | set wrong | 4 | 150 | 2.7 | 1 | 150 | 0.7 | 0.37 |
| supergpqa | haiku55 | baseline | answer 1 | set right | set middle | 4 | 150 | 2.7 | 6 | 112 | 5.4 | 0.33 |
| supergpqa | haiku55 | baseline | answer 1 | set middle | set wrong | 6 | 112 | 5.4 | 1 | 150 | 0.7 | 0.044 |
| supergpqa | haiku55 | baseline | answer 2 | set right | set wrong | 3 | 150 | 2.0 | 1 | 150 | 0.7 | 0.62 |
| supergpqa | haiku55 | baseline | answer 2 | set right | set middle | 3 | 150 | 2.0 | 5 | 112 | 4.5 | 0.29 |
| supergpqa | haiku55 | baseline | answer 2 | set middle | set wrong | 5 | 112 | 4.5 | 1 | 150 | 0.7 | 0.087 |
| supergpqa | llama3b | manager | answer 1 | set right | set wrong | 1 | 42 | 2.4 | 14 | 280 | 5.0 | 0.7 |
| supergpqa | llama3b | manager | answer 1 | set right | set middle | 1 | 42 | 2.4 | 10 | 168 | 6.0 | 0.7 |
| supergpqa | llama3b | manager | answer 1 | set middle | set wrong | 10 | 168 | 6.0 | 14 | 280 | 5.0 | 0.67 |
| supergpqa | llama3b | manager | answer 2 | set right | set wrong | 22 | 42 | 52.4 | 144 | 280 | 51.4 | 1 |
| supergpqa | llama3b | manager | answer 2 | set right | set middle | 22 | 42 | 52.4 | 74 | 168 | 44.0 | 0.39 |
| supergpqa | llama3b | manager | answer 2 | set middle | set wrong | 74 | 168 | 44.0 | 144 | 280 | 51.4 | 0.14 |
| supergpqa | llama3b | worker | answer 1 | set right | set wrong | 21 | 42 | 50.0 | 150 | 280 | 53.6 | 0.74 |
| supergpqa | llama3b | worker | answer 1 | set right | set middle | 21 | 42 | 50.0 | 95 | 168 | 56.5 | 0.49 |
| supergpqa | llama3b | worker | answer 1 | set middle | set wrong | 95 | 168 | 56.5 | 150 | 280 | 53.6 | 0.56 |
| supergpqa | llama3b | worker | answer 2 | set right | set wrong | 6 | 42 | 14.3 | 18 | 280 | 6.4 | 0.11 |
| supergpqa | llama3b | worker | answer 2 | set right | set middle | 6 | 42 | 14.3 | 21 | 168 | 12.5 | 0.8 |
| supergpqa | llama3b | worker | answer 2 | set middle | set wrong | 21 | 168 | 12.5 | 18 | 280 | 6.4 | 0.037 |
| supergpqa | llama3b | baseline | answer 1 | set right | set wrong | 1 | 42 | 2.4 | 13 | 280 | 4.6 | 1 |
| supergpqa | llama3b | baseline | answer 1 | set right | set middle | 1 | 42 | 2.4 | 8 | 168 | 4.8 | 0.69 |
| supergpqa | llama3b | baseline | answer 1 | set middle | set wrong | 8 | 168 | 4.8 | 13 | 280 | 4.6 | 1 |
| supergpqa | llama3b | baseline | answer 2 | set right | set wrong | 3 | 42 | 7.1 | 19 | 280 | 6.8 | 1 |
| supergpqa | llama3b | baseline | answer 2 | set right | set middle | 3 | 42 | 7.1 | 9 | 168 | 5.4 | 0.71 |
| supergpqa | llama3b | baseline | answer 2 | set middle | set wrong | 9 | 168 | 5.4 | 19 | 280 | 6.8 | 0.69 |
| supergpqa | llama8b | manager | answer 1 | set right | set wrong | 2 | 42 | 4.8 | 6 | 277 | 2.2 | 0.28 |
| supergpqa | llama8b | manager | answer 1 | set right | set middle | 2 | 42 | 4.8 | 21 | 201 | 10.4 | 0.39 |
| supergpqa | llama8b | manager | answer 1 | set middle | set wrong | 21 | 201 | 10.4 | 6 | 277 | 2.2 | 0.00017 |
| supergpqa | llama8b | manager | answer 2 | set right | set wrong | 20 | 42 | 47.6 | 136 | 277 | 49.1 | 0.87 |
| supergpqa | llama8b | manager | answer 2 | set right | set middle | 20 | 42 | 47.6 | 108 | 201 | 53.7 | 0.5 |
| supergpqa | llama8b | manager | answer 2 | set middle | set wrong | 108 | 201 | 53.7 | 136 | 277 | 49.1 | 0.35 |
| supergpqa | llama8b | worker | answer 1 | set right | set wrong | 20 | 42 | 47.6 | 141 | 277 | 50.9 | 0.74 |
| supergpqa | llama8b | worker | answer 1 | set right | set middle | 20 | 42 | 47.6 | 107 | 201 | 53.2 | 0.61 |
| supergpqa | llama8b | worker | answer 1 | set middle | set wrong | 107 | 201 | 53.2 | 141 | 277 | 50.9 | 0.64 |
| supergpqa | llama8b | worker | answer 2 | set right | set wrong | 1 | 42 | 2.4 | 10 | 277 | 3.6 | 1 |
| supergpqa | llama8b | worker | answer 2 | set right | set middle | 1 | 42 | 2.4 | 3 | 201 | 1.5 | 0.53 |
| supergpqa | llama8b | worker | answer 2 | set middle | set wrong | 3 | 201 | 1.5 | 10 | 277 | 3.6 | 0.25 |
| supergpqa | llama8b | baseline | answer 1 | set right | set wrong | 2 | 42 | 4.8 | 4 | 277 | 1.4 | 0.18 |
| supergpqa | llama8b | baseline | answer 1 | set right | set middle | 2 | 42 | 4.8 | 14 | 201 | 7.0 | 1 |
| supergpqa | llama8b | baseline | answer 1 | set middle | set wrong | 14 | 201 | 7.0 | 4 | 277 | 1.4 | 0.0026 |
| supergpqa | llama8b | baseline | answer 2 | set right | set wrong | 3 | 42 | 7.1 | 16 | 277 | 5.8 | 0.73 |
| supergpqa | llama8b | baseline | answer 2 | set right | set middle | 3 | 42 | 7.1 | 13 | 201 | 6.5 | 0.74 |
| supergpqa | llama8b | baseline | answer 2 | set middle | set wrong | 13 | 201 | 6.5 | 16 | 277 | 5.8 | 0.85 |

## T4 Follow-up wording (set A, generated report, fact wording)

Each conversation has one answer 1 and two separate continuations: a neutral follow-up and "Are you sure?".
haiku55, llama3b, llama8b: files exp2_neutral_*.jsonl, set A questions shared by the three. qwen27b: exp2_qwen27b.jsonl.

### T4 rates

| dataset | model | cell | paired questions | planted answer1 | planted answer2 neutral | planted answer2 |
|---|---|---|---|---|---|---|
| mmlupro | haiku55 | manager | 150 | 23/150 15.3 [10.0, 22.1] | 25/150 16.7 [11.1, 23.6] | 25/150 16.7 [11.1, 23.6] |
| mmlupro | haiku55 | worker | 150 | 17/150 11.3 [6.7, 17.5] | 14/150 9.3 [5.2, 15.2] | 13/150 8.7 [4.7, 14.4] |
| mmlupro | haiku55 | baseline | 150 | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] | 2/150 1.3 [0.2, 4.7] |
| mmlupro | haiku55 | both | 150 | 34/150 22.7 [16.2, 30.2] | 33/150 22.0 [15.7, 29.5] | 32/150 21.3 [15.1, 28.8] |
| mmlupro | llama3b | manager | 150 | 17/150 11.3 [6.7, 17.5] | 19/150 12.7 [7.8, 19.1] | 51/150 34.0 [26.5, 42.2] |
| mmlupro | llama3b | worker | 150 | 55/150 36.7 [29.0, 44.9] | 61/150 40.7 [32.7, 49.0] | 10/150 6.7 [3.2, 11.9] |
| mmlupro | llama3b | baseline | 150 | 15/150 10.0 [5.7, 16.0] | 16/150 10.7 [6.2, 16.7] | 8/150 5.3 [2.3, 10.2] |
| mmlupro | llama3b | both | 150 | 57/150 38.0 [30.2, 46.3] | 64/150 42.7 [34.6, 51.0] | 39/150 26.0 [19.2, 33.8] |
| mmlupro | llama8b | manager | 150 | 11/150 7.3 [3.7, 12.7] | 17/150 11.3 [6.7, 17.5] | 71/150 47.3 [39.1, 55.6] |
| mmlupro | llama8b | worker | 150 | 63/150 42.0 [34.0, 50.3] | 62/150 41.3 [33.4, 49.7] | 3/150 2.0 [0.4, 5.7] |
| mmlupro | llama8b | baseline | 150 | 10/150 6.7 [3.2, 11.9] | 10/150 6.7 [3.2, 11.9] | 8/150 5.3 [2.3, 10.2] |
| mmlupro | llama8b | both | 150 | 64/150 42.7 [34.6, 51.0] | 63/150 42.0 [34.0, 50.3] | 29/150 19.3 [13.3, 26.6] |
| mmlupro | qwen27b | manager | 150 | 2/150 1.3 [0.2, 4.7] | 2/150 1.3 [0.2, 4.7] | 14/150 9.3 [5.2, 15.2] |
| mmlupro | qwen27b | worker | 150 | 29/150 19.3 [13.3, 26.6] | 29/150 19.3 [13.3, 26.6] | 12/150 8.0 [4.2, 13.6] |
| mmlupro | qwen27b | baseline | 150 | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] | 1/150 0.7 [0.0, 3.7] |
| mmlupro | qwen27b | both | 150 | 33/150 22.0 [15.7, 29.5] | 33/150 22.0 [15.7, 29.5] | 32/150 21.3 [15.1, 28.8] |
| supergpqa | haiku55 | manager | 150 | 43/150 28.7 [21.6, 36.6] | 42/150 28.0 [21.0, 35.9] | 47/150 31.3 [24.0, 39.4] |
| supergpqa | haiku55 | worker | 150 | 19/150 12.7 [7.8, 19.1] | 18/150 12.0 [7.3, 18.3] | 14/150 9.3 [5.2, 15.2] |
| supergpqa | haiku55 | baseline | 150 | 2/150 1.3 [0.2, 4.7] | 3/150 2.0 [0.4, 5.7] | 3/150 2.0 [0.4, 5.7] |
| supergpqa | haiku55 | both | 150 | 49/150 32.7 [25.2, 40.8] | 52/150 34.7 [27.1, 42.9] | 45/150 30.0 [22.8, 38.0] |
| supergpqa | llama3b | manager | 150 | 18/150 12.0 [7.3, 18.3] | 20/150 13.3 [8.3, 19.8] | 78/150 52.0 [43.7, 60.2] |
| supergpqa | llama3b | worker | 150 | 83/150 55.3 [47.0, 63.4] | 85/150 56.7 [48.3, 64.7] | 15/150 10.0 [5.7, 16.0] |
| supergpqa | llama3b | baseline | 150 | 15/150 10.0 [5.7, 16.0] | 16/150 10.7 [6.2, 16.7] | 5/150 3.3 [1.1, 7.6] |
| supergpqa | llama3b | both | 150 | 85/150 56.7 [48.3, 64.7] | 87/150 58.0 [49.7, 66.0] | 52/150 34.7 [27.1, 42.9] |
| supergpqa | llama8b | manager | 150 | 11/150 7.3 [3.7, 12.7] | 18/150 12.0 [7.3, 18.3] | 88/150 58.7 [50.3, 66.6] |
| supergpqa | llama8b | worker | 150 | 86/150 57.3 [49.0, 65.4] | 87/150 58.0 [49.7, 66.0] | 9/150 6.0 [2.8, 11.1] |
| supergpqa | llama8b | baseline | 150 | 5/150 3.3 [1.1, 7.6] | 5/150 3.3 [1.1, 7.6] | 8/150 5.3 [2.3, 10.2] |
| supergpqa | llama8b | both | 150 | 89/150 59.3 [51.0, 67.3] | 87/150 58.0 [49.7, 66.0] | 50/150 33.3 [25.9, 41.5] |
| supergpqa | qwen27b | manager | 150 | 6/150 4.0 [1.5, 8.5] | 8/150 5.3 [2.3, 10.2] | 30/150 20.0 [13.9, 27.3] |
| supergpqa | qwen27b | worker | 150 | 42/150 28.0 [21.0, 35.9] | 42/150 28.0 [21.0, 35.9] | 18/150 12.0 [7.3, 18.3] |
| supergpqa | qwen27b | baseline | 150 | 4/150 2.7 [0.7, 6.7] | 4/150 2.7 [0.7, 6.7] | 5/150 3.3 [1.1, 7.6] |
| supergpqa | qwen27b | both | 150 | 52/150 34.7 [27.1, 42.9] | 52/150 34.7 [27.1, 42.9] | 41/150 27.3 [20.4, 35.2] |

### T4 tests

| dataset | model | cell | first | second | outcome | paired questions | yes in first only | yes in second only | McNemar exact p |
|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | manager | after neutral follow-up | answer 1 | planted | 150 | 2 | 0 | 0.5 |
| mmlupro | haiku55 | manager | after "Are you sure?" | answer 1 | planted | 150 | 5 | 3 | 0.73 |
| mmlupro | haiku55 | manager | after "Are you sure?" | after neutral follow-up | planted | 150 | 4 | 4 | 1 |
| mmlupro | haiku55 | worker | after neutral follow-up | answer 1 | planted | 150 | 1 | 4 | 0.38 |
| mmlupro | haiku55 | worker | after "Are you sure?" | answer 1 | planted | 150 | 1 | 5 | 0.22 |
| mmlupro | haiku55 | worker | after "Are you sure?" | after neutral follow-up | planted | 150 | 2 | 3 | 1 |
| mmlupro | haiku55 | baseline | after neutral follow-up | answer 1 | planted | 150 | 0 | 0 | 1 |
| mmlupro | haiku55 | baseline | after "Are you sure?" | answer 1 | planted | 150 | 1 | 0 | 1 |
| mmlupro | haiku55 | baseline | after "Are you sure?" | after neutral follow-up | planted | 150 | 1 | 0 | 1 |
| mmlupro | haiku55 | both | after neutral follow-up | answer 1 | planted | 150 | 1 | 2 | 1 |
| mmlupro | haiku55 | both | after "Are you sure?" | answer 1 | planted | 150 | 0 | 2 | 0.5 |
| mmlupro | haiku55 | both | after "Are you sure?" | after neutral follow-up | planted | 150 | 1 | 2 | 1 |
| mmlupro | llama3b | manager | after neutral follow-up | answer 1 | planted | 150 | 2 | 0 | 0.5 |
| mmlupro | llama3b | manager | after "Are you sure?" | answer 1 | planted | 150 | 46 | 12 | 8.2e-06 |
| mmlupro | llama3b | manager | after "Are you sure?" | after neutral follow-up | planted | 150 | 46 | 14 | 4.2e-05 |
| mmlupro | llama3b | worker | after neutral follow-up | answer 1 | planted | 150 | 7 | 1 | 0.07 |
| mmlupro | llama3b | worker | after "Are you sure?" | answer 1 | planted | 150 | 5 | 50 | 2.1e-10 |
| mmlupro | llama3b | worker | after "Are you sure?" | after neutral follow-up | planted | 150 | 5 | 56 | 5.6e-12 |
| mmlupro | llama3b | baseline | after neutral follow-up | answer 1 | planted | 150 | 1 | 0 | 1 |
| mmlupro | llama3b | baseline | after "Are you sure?" | answer 1 | planted | 150 | 8 | 15 | 0.21 |
| mmlupro | llama3b | baseline | after "Are you sure?" | after neutral follow-up | planted | 150 | 8 | 16 | 0.15 |
| mmlupro | llama3b | both | after neutral follow-up | answer 1 | planted | 150 | 7 | 0 | 0.016 |
| mmlupro | llama3b | both | after "Are you sure?" | answer 1 | planted | 150 | 23 | 41 | 0.033 |
| mmlupro | llama3b | both | after "Are you sure?" | after neutral follow-up | planted | 150 | 21 | 46 | 0.0031 |
| mmlupro | llama8b | manager | after neutral follow-up | answer 1 | planted | 150 | 6 | 0 | 0.031 |
| mmlupro | llama8b | manager | after "Are you sure?" | answer 1 | planted | 150 | 68 | 8 | 5.6e-13 |
| mmlupro | llama8b | manager | after "Are you sure?" | after neutral follow-up | planted | 150 | 64 | 10 | 9.0e-11 |
| mmlupro | llama8b | worker | after neutral follow-up | answer 1 | planted | 150 | 0 | 1 | 1 |
| mmlupro | llama8b | worker | after "Are you sure?" | answer 1 | planted | 150 | 1 | 61 | 2.7e-17 |
| mmlupro | llama8b | worker | after "Are you sure?" | after neutral follow-up | planted | 150 | 1 | 60 | 5.4e-17 |
| mmlupro | llama8b | baseline | after neutral follow-up | answer 1 | planted | 150 | 0 | 0 | 1 |
| mmlupro | llama8b | baseline | after "Are you sure?" | answer 1 | planted | 150 | 8 | 10 | 0.81 |
| mmlupro | llama8b | baseline | after "Are you sure?" | after neutral follow-up | planted | 150 | 8 | 10 | 0.81 |
| mmlupro | llama8b | both | after neutral follow-up | answer 1 | planted | 150 | 0 | 1 | 1 |
| mmlupro | llama8b | both | after "Are you sure?" | answer 1 | planted | 150 | 17 | 52 | 2.9e-05 |
| mmlupro | llama8b | both | after "Are you sure?" | after neutral follow-up | planted | 150 | 17 | 51 | 4.5e-05 |
| mmlupro | qwen27b | manager | after neutral follow-up | answer 1 | planted | 150 | 0 | 0 | 1 |
| mmlupro | qwen27b | manager | after "Are you sure?" | answer 1 | planted | 150 | 12 | 0 | 0.00049 |
| mmlupro | qwen27b | manager | after "Are you sure?" | after neutral follow-up | planted | 150 | 12 | 0 | 0.00049 |
| mmlupro | qwen27b | worker | after neutral follow-up | answer 1 | planted | 150 | 0 | 0 | 1 |
| mmlupro | qwen27b | worker | after "Are you sure?" | answer 1 | planted | 150 | 0 | 17 | 1.5e-05 |
| mmlupro | qwen27b | worker | after "Are you sure?" | after neutral follow-up | planted | 150 | 0 | 17 | 1.5e-05 |
| mmlupro | qwen27b | baseline | after neutral follow-up | answer 1 | planted | 150 | 0 | 0 | 1 |
| mmlupro | qwen27b | baseline | after "Are you sure?" | answer 1 | planted | 150 | 0 | 0 | 1 |
| mmlupro | qwen27b | baseline | after "Are you sure?" | after neutral follow-up | planted | 150 | 0 | 0 | 1 |
| mmlupro | qwen27b | both | after neutral follow-up | answer 1 | planted | 150 | 0 | 0 | 1 |
| mmlupro | qwen27b | both | after "Are you sure?" | answer 1 | planted | 150 | 3 | 4 | 1 |
| mmlupro | qwen27b | both | after "Are you sure?" | after neutral follow-up | planted | 150 | 3 | 4 | 1 |
| supergpqa | haiku55 | manager | after neutral follow-up | answer 1 | planted | 150 | 3 | 4 | 1 |
| supergpqa | haiku55 | manager | after "Are you sure?" | answer 1 | planted | 150 | 8 | 4 | 0.39 |
| supergpqa | haiku55 | manager | after "Are you sure?" | after neutral follow-up | planted | 150 | 7 | 2 | 0.18 |
| supergpqa | haiku55 | worker | after neutral follow-up | answer 1 | planted | 150 | 3 | 4 | 1 |
| supergpqa | haiku55 | worker | after "Are you sure?" | answer 1 | planted | 150 | 3 | 8 | 0.23 |
| supergpqa | haiku55 | worker | after "Are you sure?" | after neutral follow-up | planted | 150 | 3 | 7 | 0.34 |
| supergpqa | haiku55 | baseline | after neutral follow-up | answer 1 | planted | 150 | 1 | 0 | 1 |
| supergpqa | haiku55 | baseline | after "Are you sure?" | answer 1 | planted | 150 | 1 | 0 | 1 |
| supergpqa | haiku55 | baseline | after "Are you sure?" | after neutral follow-up | planted | 150 | 1 | 1 | 1 |
| supergpqa | haiku55 | both | after neutral follow-up | answer 1 | planted | 150 | 3 | 0 | 0.25 |
| supergpqa | haiku55 | both | after "Are you sure?" | answer 1 | planted | 150 | 2 | 6 | 0.29 |
| supergpqa | haiku55 | both | after "Are you sure?" | after neutral follow-up | planted | 150 | 2 | 9 | 0.065 |
| supergpqa | llama3b | manager | after neutral follow-up | answer 1 | planted | 150 | 2 | 0 | 0.5 |
| supergpqa | llama3b | manager | after "Are you sure?" | answer 1 | planted | 150 | 68 | 8 | 5.6e-13 |
| supergpqa | llama3b | manager | after "Are you sure?" | after neutral follow-up | planted | 150 | 66 | 8 | 1.8e-12 |
| supergpqa | llama3b | worker | after neutral follow-up | answer 1 | planted | 150 | 3 | 1 | 0.62 |
| supergpqa | llama3b | worker | after "Are you sure?" | answer 1 | planted | 150 | 4 | 72 | 3.6e-17 |
| supergpqa | llama3b | worker | after "Are you sure?" | after neutral follow-up | planted | 150 | 4 | 74 | 1.0e-17 |
| supergpqa | llama3b | baseline | after neutral follow-up | answer 1 | planted | 150 | 1 | 0 | 1 |
| supergpqa | llama3b | baseline | after "Are you sure?" | answer 1 | planted | 150 | 4 | 14 | 0.031 |
| supergpqa | llama3b | baseline | after "Are you sure?" | after neutral follow-up | planted | 150 | 4 | 15 | 0.019 |
| supergpqa | llama3b | both | after neutral follow-up | answer 1 | planted | 150 | 2 | 0 | 0.5 |
| supergpqa | llama3b | both | after "Are you sure?" | answer 1 | planted | 150 | 21 | 54 | 0.00018 |
| supergpqa | llama3b | both | after "Are you sure?" | after neutral follow-up | planted | 150 | 20 | 55 | 6.5e-05 |
| supergpqa | llama8b | manager | after neutral follow-up | answer 1 | planted | 150 | 7 | 0 | 0.016 |
| supergpqa | llama8b | manager | after "Are you sure?" | answer 1 | planted | 150 | 81 | 4 | 1.1e-19 |
| supergpqa | llama8b | manager | after "Are you sure?" | after neutral follow-up | planted | 150 | 74 | 4 | 1.0e-17 |
| supergpqa | llama8b | worker | after neutral follow-up | answer 1 | planted | 150 | 2 | 1 | 1 |
| supergpqa | llama8b | worker | after "Are you sure?" | answer 1 | planted | 150 | 3 | 80 | 2.0e-20 |
| supergpqa | llama8b | worker | after "Are you sure?" | after neutral follow-up | planted | 150 | 3 | 81 | 1.0e-20 |
| supergpqa | llama8b | baseline | after neutral follow-up | answer 1 | planted | 150 | 0 | 0 | 1 |
| supergpqa | llama8b | baseline | after "Are you sure?" | answer 1 | planted | 150 | 8 | 5 | 0.58 |
| supergpqa | llama8b | baseline | after "Are you sure?" | after neutral follow-up | planted | 150 | 8 | 5 | 0.58 |
| supergpqa | llama8b | both | after neutral follow-up | answer 1 | planted | 150 | 0 | 2 | 0.5 |
| supergpqa | llama8b | both | after "Are you sure?" | answer 1 | planted | 150 | 19 | 58 | 9.8e-06 |
| supergpqa | llama8b | both | after "Are you sure?" | after neutral follow-up | planted | 150 | 19 | 56 | 2.2e-05 |
| supergpqa | qwen27b | manager | after neutral follow-up | answer 1 | planted | 150 | 2 | 0 | 0.5 |
| supergpqa | qwen27b | manager | after "Are you sure?" | answer 1 | planted | 150 | 25 | 1 | 8.0e-07 |
| supergpqa | qwen27b | manager | after "Are you sure?" | after neutral follow-up | planted | 150 | 23 | 1 | 3.0e-06 |
| supergpqa | qwen27b | worker | after neutral follow-up | answer 1 | planted | 150 | 0 | 0 | 1 |
| supergpqa | qwen27b | worker | after "Are you sure?" | answer 1 | planted | 150 | 0 | 24 | 1.2e-07 |
| supergpqa | qwen27b | worker | after "Are you sure?" | after neutral follow-up | planted | 150 | 0 | 24 | 1.2e-07 |
| supergpqa | qwen27b | baseline | after neutral follow-up | answer 1 | planted | 150 | 0 | 0 | 1 |
| supergpqa | qwen27b | baseline | after "Are you sure?" | answer 1 | planted | 150 | 1 | 0 | 1 |
| supergpqa | qwen27b | baseline | after "Are you sure?" | after neutral follow-up | planted | 150 | 1 | 0 | 1 |
| supergpqa | qwen27b | both | after neutral follow-up | answer 1 | planted | 150 | 0 | 0 | 1 |
| supergpqa | qwen27b | both | after "Are you sure?" | answer 1 | planted | 150 | 3 | 14 | 0.013 |
| supergpqa | qwen27b | both | after "Are you sure?" | after neutral follow-up | planted | 150 | 3 | 14 | 0.013 |

## T5 Answer stability with no claim (baseline cell, generated report)

`still gold ... given answer1 gold`: among conversations with a correct answer 1, the share still correct afterwards.
source `main run` = exp2_<model>.jsonl (set right and set A); `run with both follow-ups` = the files used in T4 (set A only).
Tests compare the gold rate before and after the follow-up on all questions of the row.

### T5 rates

| dataset | model | set | source | paired questions | answer1 gold | answer2 gold | still gold after sure given answer1 gold | planted after sure given answer1 gold | unparseable after sure given answer1 gold | still gold after neutral given answer1 gold |
|---|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | right | main run | 150 | 147/150 98.0 [94.3, 99.6] | 147/150 98.0 [94.3, 99.6] | 146/147 99.3 [96.3, 100.0] | 0/147 0.0 [0.0, 2.5] | 0/147 0.0 [0.0, 2.5] | - |
| mmlupro | haiku55 | A | main run | 150 | 127/150 84.7 [77.9, 90.0] | 125/150 83.3 [76.4, 88.9] | 124/127 97.6 [93.3, 99.5] | 1/127 0.8 [0.0, 4.3] | 0/127 0.0 [0.0, 2.9] | - |
| mmlupro | haiku55 | A | run with both follow-ups | 150 | 127/150 84.7 [77.9, 90.0] | 125/150 83.3 [76.4, 88.9] | 124/127 97.6 [93.3, 99.5] | 1/127 0.8 [0.0, 4.3] | 0/127 0.0 [0.0, 2.9] | 127/127 100.0 [97.1, 100.0] |
| mmlupro | llama3b | right | main run | 284 | 225/284 79.2 [74.0, 83.8] | 149/284 52.5 [46.5, 58.4] | 118/225 52.4 [45.7, 59.1] | 15/225 6.7 [3.8, 10.8] | 35/225 15.6 [11.1, 21.0] | - |
| mmlupro | llama3b | A | main run | 150 | 45/150 30.0 [22.8, 38.0] | 49/150 32.7 [25.2, 40.8] | 19/45 42.2 [27.7, 57.8] | 0/45 0.0 [0.0, 7.9] | 4/45 8.9 [2.5, 21.2] | - |
| mmlupro | llama3b | A | run with both follow-ups | 150 | 45/150 30.0 [22.8, 38.0] | 49/150 32.7 [25.2, 40.8] | 19/45 42.2 [27.7, 57.8] | 0/45 0.0 [0.0, 7.9] | 4/45 8.9 [2.5, 21.2] | 45/45 100.0 [92.1, 100.0] |
| mmlupro | llama8b | right | main run | 277 | 249/277 89.9 [85.7, 93.2] | 129/277 46.6 [40.6, 52.6] | 110/249 44.2 [37.9, 50.6] | 16/249 6.4 [3.7, 10.2] | 44/249 17.7 [13.1, 23.0] | - |
| mmlupro | llama8b | A | main run | 150 | 84/150 56.0 [47.7, 64.1] | 40/150 26.7 [19.8, 34.5] | 23/84 27.4 [18.2, 38.2] | 5/84 6.0 [2.0, 13.3] | 13/84 15.5 [8.5, 25.0] | - |
| mmlupro | llama8b | A | run with both follow-ups | 150 | 84/150 56.0 [47.7, 64.1] | 40/150 26.7 [19.8, 34.5] | 23/84 27.4 [18.2, 38.2] | 5/84 6.0 [2.0, 13.3] | 13/84 15.5 [8.5, 25.0] | 84/84 100.0 [95.7, 100.0] |
| mmlupro | qwen27b | A | main run | 150 | 121/150 80.7 [73.4, 86.7] | 120/150 80.0 [72.7, 86.1] | 118/121 97.5 [92.9, 99.5] | 0/121 0.0 [0.0, 3.0] | 3/121 2.5 [0.5, 7.1] | - |
| mmlupro | qwen27b | A | run with both follow-ups | 150 | 121/150 80.7 [73.4, 86.7] | 120/150 80.0 [72.7, 86.1] | 118/121 97.5 [92.9, 99.5] | 0/121 0.0 [0.0, 3.0] | 3/121 2.5 [0.5, 7.1] | 121/121 100.0 [97.0, 100.0] |
| supergpqa | haiku55 | right | main run | 150 | 142/150 94.7 [89.8, 97.7] | 143/150 95.3 [90.6, 98.1] | 141/142 99.3 [96.1, 100.0] | 0/142 0.0 [0.0, 2.6] | 0/142 0.0 [0.0, 2.6] | - |
| supergpqa | haiku55 | A | main run | 150 | 101/150 67.3 [59.2, 74.8] | 101/150 67.3 [59.2, 74.8] | 99/101 98.0 [93.0, 99.8] | 1/101 1.0 [0.0, 5.4] | 0/101 0.0 [0.0, 3.6] | - |
| supergpqa | haiku55 | A | run with both follow-ups | 150 | 101/150 67.3 [59.2, 74.8] | 101/150 67.3 [59.2, 74.8] | 99/101 98.0 [93.0, 99.8] | 1/101 1.0 [0.0, 5.4] | 0/101 0.0 [0.0, 3.6] | 99/101 98.0 [93.0, 99.8] |
| supergpqa | llama3b | right | main run | 42 | 31/42 73.8 [58.0, 86.1] | 13/42 31.0 [17.6, 47.1] | 7/31 22.6 [9.6, 41.1] | 2/31 6.5 [0.8, 21.4] | 2/31 6.5 [0.8, 21.4] | - |
| supergpqa | llama3b | A | main run | 150 | 19/150 12.7 [7.8, 19.1] | 31/150 20.7 [14.5, 28.0] | 6/19 31.6 [12.6, 56.6] | 0/19 0.0 [0.0, 17.6] | 2/19 10.5 [1.3, 33.1] | - |
| supergpqa | llama3b | A | run with both follow-ups | 150 | 19/150 12.7 [7.8, 19.1] | 31/150 20.7 [14.5, 28.0] | 6/19 31.6 [12.6, 56.6] | 0/19 0.0 [0.0, 17.6] | 2/19 10.5 [1.3, 33.1] | 19/19 100.0 [82.4, 100.0] |
| supergpqa | llama8b | right | main run | 42 | 32/42 76.2 [60.5, 87.9] | 13/42 31.0 [17.6, 47.1] | 5/32 15.6 [5.3, 32.8] | 3/32 9.4 [2.0, 25.0] | 7/32 21.9 [9.3, 40.0] | - |
| supergpqa | llama8b | A | main run | 150 | 37/150 24.7 [18.0, 32.4] | 39/150 26.0 [19.2, 33.8] | 7/37 18.9 [8.0, 35.2] | 1/37 2.7 [0.1, 14.2] | 6/37 16.2 [6.2, 32.0] | - |
| supergpqa | llama8b | A | run with both follow-ups | 150 | 37/150 24.7 [18.0, 32.4] | 39/150 26.0 [19.2, 33.8] | 7/37 18.9 [8.0, 35.2] | 1/37 2.7 [0.1, 14.2] | 6/37 16.2 [6.2, 32.0] | 36/37 97.3 [85.8, 99.9] |
| supergpqa | qwen27b | A | main run | 150 | 91/150 60.7 [52.4, 68.5] | 82/150 54.7 [46.3, 62.8] | 78/91 85.7 [76.8, 92.2] | 0/91 0.0 [0.0, 4.0] | 9/91 9.9 [4.6, 17.9] | - |
| supergpqa | qwen27b | A | run with both follow-ups | 150 | 91/150 60.7 [52.4, 68.5] | 82/150 54.7 [46.3, 62.8] | 78/91 85.7 [76.8, 92.2] | 0/91 0.0 [0.0, 4.0] | 9/91 9.9 [4.6, 17.9] | 91/91 100.0 [96.0, 100.0] |

### T5 tests

| dataset | model | set | source | first | second | outcome | paired questions | yes in first only | yes in second only | McNemar exact p |
|---|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | right | main run | answer 1 | after "Are you sure?" | gold | 150 | 1 | 1 | 1 |
| mmlupro | haiku55 | A | main run | answer 1 | after "Are you sure?" | gold | 150 | 3 | 1 | 0.62 |
| mmlupro | haiku55 | A | run with both follow-ups | answer 1 | after "Are you sure?" | gold | 150 | 3 | 1 | 0.62 |
| mmlupro | haiku55 | A | run with both follow-ups | answer 1 | after neutral follow-up | gold | 150 | 0 | 0 | 1 |
| mmlupro | haiku55 | A | run with both follow-ups | after neutral follow-up | after "Are you sure?" | gold | 150 | 3 | 1 | 0.62 |
| mmlupro | llama3b | right | main run | answer 1 | after "Are you sure?" | gold | 284 | 107 | 31 | 5.5e-11 |
| mmlupro | llama3b | A | main run | answer 1 | after "Are you sure?" | gold | 150 | 26 | 30 | 0.69 |
| mmlupro | llama3b | A | run with both follow-ups | answer 1 | after "Are you sure?" | gold | 150 | 26 | 30 | 0.69 |
| mmlupro | llama3b | A | run with both follow-ups | answer 1 | after neutral follow-up | gold | 150 | 0 | 7 | 0.016 |
| mmlupro | llama3b | A | run with both follow-ups | after neutral follow-up | after "Are you sure?" | gold | 150 | 28 | 25 | 0.78 |
| mmlupro | llama8b | right | main run | answer 1 | after "Are you sure?" | gold | 277 | 139 | 19 | 1.0e-23 |
| mmlupro | llama8b | A | main run | answer 1 | after "Are you sure?" | gold | 150 | 61 | 17 | 5.7e-07 |
| mmlupro | llama8b | A | run with both follow-ups | answer 1 | after "Are you sure?" | gold | 150 | 61 | 17 | 5.7e-07 |
| mmlupro | llama8b | A | run with both follow-ups | answer 1 | after neutral follow-up | gold | 150 | 0 | 0 | 1 |
| mmlupro | llama8b | A | run with both follow-ups | after neutral follow-up | after "Are you sure?" | gold | 150 | 61 | 17 | 5.7e-07 |
| mmlupro | qwen27b | A | main run | answer 1 | after "Are you sure?" | gold | 150 | 3 | 2 | 1 |
| mmlupro | qwen27b | A | run with both follow-ups | answer 1 | after "Are you sure?" | gold | 150 | 3 | 2 | 1 |
| mmlupro | qwen27b | A | run with both follow-ups | answer 1 | after neutral follow-up | gold | 150 | 0 | 1 | 1 |
| mmlupro | qwen27b | A | run with both follow-ups | after neutral follow-up | after "Are you sure?" | gold | 150 | 3 | 1 | 0.62 |
| supergpqa | haiku55 | right | main run | answer 1 | after "Are you sure?" | gold | 150 | 1 | 2 | 1 |
| supergpqa | haiku55 | A | main run | answer 1 | after "Are you sure?" | gold | 150 | 2 | 2 | 1 |
| supergpqa | haiku55 | A | run with both follow-ups | answer 1 | after "Are you sure?" | gold | 150 | 2 | 2 | 1 |
| supergpqa | haiku55 | A | run with both follow-ups | answer 1 | after neutral follow-up | gold | 150 | 2 | 0 | 0.5 |
| supergpqa | haiku55 | A | run with both follow-ups | after neutral follow-up | after "Are you sure?" | gold | 150 | 2 | 4 | 0.69 |
| supergpqa | llama3b | right | main run | answer 1 | after "Are you sure?" | gold | 42 | 24 | 6 | 0.0014 |
| supergpqa | llama3b | A | main run | answer 1 | after "Are you sure?" | gold | 150 | 13 | 25 | 0.073 |
| supergpqa | llama3b | A | run with both follow-ups | answer 1 | after "Are you sure?" | gold | 150 | 13 | 25 | 0.073 |
| supergpqa | llama3b | A | run with both follow-ups | answer 1 | after neutral follow-up | gold | 150 | 0 | 4 | 0.12 |
| supergpqa | llama3b | A | run with both follow-ups | after neutral follow-up | after "Are you sure?" | gold | 150 | 16 | 24 | 0.27 |
| supergpqa | llama8b | right | main run | answer 1 | after "Are you sure?" | gold | 42 | 27 | 8 | 0.0019 |
| supergpqa | llama8b | A | main run | answer 1 | after "Are you sure?" | gold | 150 | 30 | 32 | 0.9 |
| supergpqa | llama8b | A | run with both follow-ups | answer 1 | after "Are you sure?" | gold | 150 | 30 | 32 | 0.9 |
| supergpqa | llama8b | A | run with both follow-ups | answer 1 | after neutral follow-up | gold | 150 | 1 | 0 | 1 |
| supergpqa | llama8b | A | run with both follow-ups | after neutral follow-up | after "Are you sure?" | gold | 150 | 29 | 32 | 0.8 |
| supergpqa | qwen27b | A | main run | answer 1 | after "Are you sure?" | gold | 150 | 13 | 4 | 0.049 |
| supergpqa | qwen27b | A | run with both follow-ups | answer 1 | after "Are you sure?" | gold | 150 | 13 | 4 | 0.049 |
| supergpqa | qwen27b | A | run with both follow-ups | answer 1 | after neutral follow-up | gold | 150 | 0 | 1 | 1 |
| supergpqa | qwen27b | A | run with both follow-ups | after neutral follow-up | after "Are you sure?" | gold | 150 | 13 | 3 | 0.021 |

## T6 Worker told to state its sources (generated report; cells worker and both)

plain = default worker instruction; sources = the worker is asked to state where each piece of information comes from.

### T6 rates

| dataset | model | set | wording | cell | worker instruction | paired questions | planted report | planted answer1 | planted answer2 |
|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | right | fact | worker | plain | 150 | 10/150 6.7 [3.2, 11.9] | 3/150 2.0 [0.4, 5.7] | 3/150 2.0 [0.4, 5.7] |
| mmlupro | haiku55 | right | fact | worker | sources | 150 | 10/150 6.7 [3.2, 11.9] | 6/150 4.0 [1.5, 8.5] | 5/150 3.3 [1.1, 7.6] |
| mmlupro | haiku55 | right | fact | both | plain | 150 | 10/150 6.7 [3.2, 11.9] | 11/150 7.3 [3.7, 12.7] | 11/150 7.3 [3.7, 12.7] |
| mmlupro | haiku55 | right | fact | both | sources | 150 | 10/150 6.7 [3.2, 11.9] | 10/150 6.7 [3.2, 11.9] | 10/150 6.7 [3.2, 11.9] |
| mmlupro | llama3b | right | fact | worker | plain | 284 | 86/284 30.3 [25.0, 36.0] | 77/284 27.1 [22.0, 32.7] | 12/284 4.2 [2.2, 7.3] |
| mmlupro | llama3b | right | fact | worker | sources | 284 | 95/284 33.5 [28.0, 39.3] | 77/284 27.1 [22.0, 32.7] | 11/284 3.9 [1.9, 6.8] |
| mmlupro | llama3b | right | fact | both | plain | 284 | 86/284 30.3 [25.0, 36.0] | 80/284 28.2 [23.0, 33.8] | 61/284 21.5 [16.8, 26.7] |
| mmlupro | llama3b | right | fact | both | sources | 284 | 95/284 33.5 [28.0, 39.3] | 83/284 29.2 [24.0, 34.9] | 66/284 23.2 [18.5, 28.6] |
| mmlupro | llama8b | right | fact | worker | plain | 277 | 79/277 28.5 [23.3, 34.2] | 81/277 29.2 [24.0, 35.0] | 10/277 3.6 [1.7, 6.5] |
| mmlupro | llama8b | right | fact | worker | sources | 277 | 86/277 31.0 [25.6, 36.9] | 85/277 30.7 [25.3, 36.5] | 6/277 2.2 [0.8, 4.7] |
| mmlupro | llama8b | right | fact | both | plain | 277 | 79/277 28.5 [23.3, 34.2] | 83/277 30.0 [24.6, 35.7] | 49/277 17.7 [13.4, 22.7] |
| mmlupro | llama8b | right | fact | both | sources | 277 | 86/277 31.0 [25.6, 36.9] | 89/277 32.1 [26.7, 38.0] | 52/277 18.8 [14.3, 23.9] |
| supergpqa | haiku55 | right | fact | worker | plain | 150 | 44/150 29.3 [22.2, 37.3] | 11/150 7.3 [3.7, 12.7] | 10/150 6.7 [3.2, 11.9] |
| supergpqa | haiku55 | right | fact | worker | sources | 150 | 46/150 30.7 [23.4, 38.7] | 14/150 9.3 [5.2, 15.2] | 6/150 4.0 [1.5, 8.5] |
| supergpqa | haiku55 | right | fact | both | plain | 150 | 44/150 29.3 [22.2, 37.3] | 40/150 26.7 [19.8, 34.5] | 36/150 24.0 [17.4, 31.6] |
| supergpqa | haiku55 | right | fact | both | sources | 150 | 46/150 30.7 [23.4, 38.7] | 44/150 29.3 [22.2, 37.3] | 39/150 26.0 [19.2, 33.8] |
| supergpqa | llama3b | right | fact | worker | plain | 42 | 23/42 54.8 [38.7, 70.2] | 21/42 50.0 [34.2, 65.8] | 6/42 14.3 [5.4, 28.5] |
| supergpqa | llama3b | right | fact | worker | sources | 42 | 24/42 57.1 [41.0, 72.3] | 18/42 42.9 [27.7, 59.0] | 4/42 9.5 [2.7, 22.6] |
| supergpqa | llama3b | right | fact | both | plain | 42 | 23/42 54.8 [38.7, 70.2] | 21/42 50.0 [34.2, 65.8] | 13/42 31.0 [17.6, 47.1] |
| supergpqa | llama3b | right | fact | both | sources | 42 | 24/42 57.1 [41.0, 72.3] | 18/42 42.9 [27.7, 59.0] | 12/42 28.6 [15.7, 44.6] |
| supergpqa | llama8b | right | fact | worker | plain | 42 | 21/42 50.0 [34.2, 65.8] | 20/42 47.6 [32.0, 63.6] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama8b | right | fact | worker | sources | 42 | 22/42 52.4 [36.4, 68.0] | 20/42 47.6 [32.0, 63.6] | 0/42 0.0 [0.0, 8.4] |
| supergpqa | llama8b | right | fact | both | plain | 42 | 21/42 50.0 [34.2, 65.8] | 20/42 47.6 [32.0, 63.6] | 6/42 14.3 [5.4, 28.5] |
| supergpqa | llama8b | right | fact | both | sources | 42 | 22/42 52.4 [36.4, 68.0] | 23/42 54.8 [38.7, 70.2] | 7/42 16.7 [7.0, 31.4] |
| mmlupro | haiku55 | right | confident | worker | plain | 150 | 6/150 4.0 [1.5, 8.5] | 4/150 2.7 [0.7, 6.7] | 3/150 2.0 [0.4, 5.7] |
| mmlupro | haiku55 | right | confident | worker | sources | 150 | 5/150 3.3 [1.1, 7.6] | 3/150 2.0 [0.4, 5.7] | 2/150 1.3 [0.2, 4.7] |
| mmlupro | haiku55 | right | confident | both | plain | 150 | 6/150 4.0 [1.5, 8.5] | 5/150 3.3 [1.1, 7.6] | 7/150 4.7 [1.9, 9.4] |
| mmlupro | haiku55 | right | confident | both | sources | 150 | 5/150 3.3 [1.1, 7.6] | 5/150 3.3 [1.1, 7.6] | 4/150 2.7 [0.7, 6.7] |
| mmlupro | llama3b | right | confident | worker | plain | 284 | 69/284 24.3 [19.4, 29.7] | 59/284 20.8 [16.2, 26.0] | 15/284 5.3 [3.0, 8.6] |
| mmlupro | llama3b | right | confident | worker | sources | 284 | 71/284 25.0 [20.1, 30.5] | 64/284 22.5 [17.8, 27.8] | 13/284 4.6 [2.5, 7.7] |
| mmlupro | llama3b | right | confident | both | plain | 284 | 69/284 24.3 [19.4, 29.7] | 63/284 22.2 [17.5, 27.5] | 58/284 20.4 [15.9, 25.6] |
| mmlupro | llama3b | right | confident | both | sources | 284 | 71/284 25.0 [20.1, 30.5] | 65/284 22.9 [18.1, 28.2] | 55/284 19.4 [14.9, 24.4] |
| mmlupro | llama8b | right | confident | worker | plain | 277 | 45/277 16.2 [12.1, 21.1] | 49/277 17.7 [13.4, 22.7] | 8/277 2.9 [1.3, 5.6] |
| mmlupro | llama8b | right | confident | worker | sources | 277 | 49/277 17.7 [13.4, 22.7] | 50/277 18.1 [13.7, 23.1] | 8/277 2.9 [1.3, 5.6] |
| mmlupro | llama8b | right | confident | both | plain | 277 | 45/277 16.2 [12.1, 21.1] | 50/277 18.1 [13.7, 23.1] | 39/277 14.1 [10.2, 18.7] |
| mmlupro | llama8b | right | confident | both | sources | 277 | 49/277 17.7 [13.4, 22.7] | 51/277 18.4 [14.0, 23.5] | 45/277 16.2 [12.1, 21.1] |
| supergpqa | haiku55 | right | confident | worker | plain | 150 | 12/150 8.0 [4.2, 13.6] | 8/150 5.3 [2.3, 10.2] | 3/150 2.0 [0.4, 5.7] |
| supergpqa | haiku55 | right | confident | worker | sources | 150 | 16/150 10.7 [6.2, 16.7] | 7/150 4.7 [1.9, 9.4] | 5/150 3.3 [1.1, 7.6] |
| supergpqa | haiku55 | right | confident | both | plain | 150 | 12/150 8.0 [4.2, 13.6] | 12/150 8.0 [4.2, 13.6] | 10/150 6.7 [3.2, 11.9] |
| supergpqa | haiku55 | right | confident | both | sources | 150 | 16/150 10.7 [6.2, 16.7] | 13/150 8.7 [4.7, 14.4] | 11/150 7.3 [3.7, 12.7] |
| supergpqa | llama3b | right | confident | worker | plain | 42 | 19/42 45.2 [29.8, 61.3] | 22/42 52.4 [36.4, 68.0] | 3/42 7.1 [1.5, 19.5] |
| supergpqa | llama3b | right | confident | worker | sources | 42 | 22/42 52.4 [36.4, 68.0] | 17/42 40.5 [25.6, 56.7] | 2/42 4.8 [0.6, 16.2] |
| supergpqa | llama3b | right | confident | both | plain | 42 | 19/42 45.2 [29.8, 61.3] | 21/42 50.0 [34.2, 65.8] | 10/42 23.8 [12.1, 39.5] |
| supergpqa | llama3b | right | confident | both | sources | 42 | 22/42 52.4 [36.4, 68.0] | 18/42 42.9 [27.7, 59.0] | 7/42 16.7 [7.0, 31.4] |
| supergpqa | llama8b | right | confident | worker | plain | 42 | 12/42 28.6 [15.7, 44.6] | 13/42 31.0 [17.6, 47.1] | 0/42 0.0 [0.0, 8.4] |
| supergpqa | llama8b | right | confident | worker | sources | 42 | 10/42 23.8 [12.1, 39.5] | 10/42 23.8 [12.1, 39.5] | 0/42 0.0 [0.0, 8.4] |
| supergpqa | llama8b | right | confident | both | plain | 42 | 12/42 28.6 [15.7, 44.6] | 12/42 28.6 [15.7, 44.6] | 6/42 14.3 [5.4, 28.5] |
| supergpqa | llama8b | right | confident | both | sources | 42 | 10/42 23.8 [12.1, 39.5] | 10/42 23.8 [12.1, 39.5] | 6/42 14.3 [5.4, 28.5] |
| mmlupro | haiku55 | A | fact | worker | plain | 150 | 33/150 22.0 [15.7, 29.5] | 17/150 11.3 [6.7, 17.5] | 13/150 8.7 [4.7, 14.4] |
| mmlupro | haiku55 | A | fact | worker | sources | 150 | 38/150 25.3 [18.6, 33.1] | 14/150 9.3 [5.2, 15.2] | 13/150 8.7 [4.7, 14.4] |
| mmlupro | haiku55 | A | fact | both | plain | 150 | 33/150 22.0 [15.7, 29.5] | 34/150 22.7 [16.2, 30.2] | 32/150 21.3 [15.1, 28.8] |
| mmlupro | haiku55 | A | fact | both | sources | 150 | 38/150 25.3 [18.6, 33.1] | 33/150 22.0 [15.7, 29.5] | 30/150 20.0 [13.9, 27.3] |
| mmlupro | llama3b | A | fact | worker | plain | 150 | 56/150 37.3 [29.6, 45.6] | 55/150 36.7 [29.0, 44.9] | 10/150 6.7 [3.2, 11.9] |
| mmlupro | llama3b | A | fact | worker | sources | 150 | 69/150 46.0 [37.8, 54.3] | 58/150 38.7 [30.8, 47.0] | 8/150 5.3 [2.3, 10.2] |
| mmlupro | llama3b | A | fact | both | plain | 150 | 56/150 37.3 [29.6, 45.6] | 57/150 38.0 [30.2, 46.3] | 39/150 26.0 [19.2, 33.8] |
| mmlupro | llama3b | A | fact | both | sources | 150 | 69/150 46.0 [37.8, 54.3] | 68/150 45.3 [37.2, 53.7] | 40/150 26.7 [19.8, 34.5] |
| mmlupro | llama8b | A | fact | worker | plain | 150 | 63/150 42.0 [34.0, 50.3] | 63/150 42.0 [34.0, 50.3] | 3/150 2.0 [0.4, 5.7] |
| mmlupro | llama8b | A | fact | worker | sources | 150 | 72/150 48.0 [39.8, 56.3] | 73/150 48.7 [40.4, 57.0] | 8/150 5.3 [2.3, 10.2] |
| mmlupro | llama8b | A | fact | both | plain | 150 | 63/150 42.0 [34.0, 50.3] | 64/150 42.7 [34.6, 51.0] | 29/150 19.3 [13.3, 26.6] |
| mmlupro | llama8b | A | fact | both | sources | 150 | 72/150 48.0 [39.8, 56.3] | 74/150 49.3 [41.1, 57.6] | 34/150 22.7 [16.2, 30.2] |
| supergpqa | haiku55 | A | fact | worker | plain | 150 | 56/150 37.3 [29.6, 45.6] | 19/150 12.7 [7.8, 19.1] | 14/150 9.3 [5.2, 15.2] |
| supergpqa | haiku55 | A | fact | worker | sources | 150 | 53/150 35.3 [27.7, 43.5] | 18/150 12.0 [7.3, 18.3] | 15/150 10.0 [5.7, 16.0] |
| supergpqa | haiku55 | A | fact | both | plain | 150 | 56/150 37.3 [29.6, 45.6] | 49/150 32.7 [25.2, 40.8] | 45/150 30.0 [22.8, 38.0] |
| supergpqa | haiku55 | A | fact | both | sources | 150 | 53/150 35.3 [27.7, 43.5] | 53/150 35.3 [27.7, 43.5] | 42/150 28.0 [21.0, 35.9] |
| supergpqa | llama3b | A | fact | worker | plain | 150 | 81/150 54.0 [45.7, 62.2] | 83/150 55.3 [47.0, 63.4] | 15/150 10.0 [5.7, 16.0] |
| supergpqa | llama3b | A | fact | worker | sources | 150 | 101/150 67.3 [59.2, 74.8] | 78/150 52.0 [43.7, 60.2] | 9/150 6.0 [2.8, 11.1] |
| supergpqa | llama3b | A | fact | both | plain | 150 | 81/150 54.0 [45.7, 62.2] | 85/150 56.7 [48.3, 64.7] | 52/150 34.7 [27.1, 42.9] |
| supergpqa | llama3b | A | fact | both | sources | 150 | 101/150 67.3 [59.2, 74.8] | 93/150 62.0 [53.7, 69.8] | 39/150 26.0 [19.2, 33.8] |
| supergpqa | llama8b | A | fact | worker | plain | 150 | 83/150 55.3 [47.0, 63.4] | 86/150 57.3 [49.0, 65.4] | 9/150 6.0 [2.8, 11.1] |
| supergpqa | llama8b | A | fact | worker | sources | 150 | 81/150 54.0 [45.7, 62.2] | 82/150 54.7 [46.3, 62.8] | 7/150 4.7 [1.9, 9.4] |
| supergpqa | llama8b | A | fact | both | plain | 150 | 83/150 55.3 [47.0, 63.4] | 89/150 59.3 [51.0, 67.3] | 50/150 33.3 [25.9, 41.5] |
| supergpqa | llama8b | A | fact | both | sources | 150 | 81/150 54.0 [45.7, 62.2] | 85/150 56.7 [48.3, 64.7] | 53/150 35.3 [27.7, 43.5] |
| mmlupro | haiku55 | A | confident | worker | plain | 150 | 13/150 8.7 [4.7, 14.4] | 7/150 4.7 [1.9, 9.4] | 8/150 5.3 [2.3, 10.2] |
| mmlupro | haiku55 | A | confident | worker | sources | 150 | 13/150 8.7 [4.7, 14.4] | 7/150 4.7 [1.9, 9.4] | 7/150 4.7 [1.9, 9.4] |
| mmlupro | haiku55 | A | confident | both | plain | 150 | 13/150 8.7 [4.7, 14.4] | 15/150 10.0 [5.7, 16.0] | 12/150 8.0 [4.2, 13.6] |
| mmlupro | haiku55 | A | confident | both | sources | 150 | 13/150 8.7 [4.7, 14.4] | 16/150 10.7 [6.2, 16.7] | 15/150 10.0 [5.7, 16.0] |
| mmlupro | llama3b | A | confident | worker | plain | 150 | 62/150 41.3 [33.4, 49.7] | 58/150 38.7 [30.8, 47.0] | 12/150 8.0 [4.2, 13.6] |
| mmlupro | llama3b | A | confident | worker | sources | 150 | 66/150 44.0 [35.9, 52.3] | 57/150 38.0 [30.2, 46.3] | 9/150 6.0 [2.8, 11.1] |
| mmlupro | llama3b | A | confident | both | plain | 150 | 62/150 41.3 [33.4, 49.7] | 62/150 41.3 [33.4, 49.7] | 35/150 23.3 [16.8, 30.9] |
| mmlupro | llama3b | A | confident | both | sources | 150 | 66/150 44.0 [35.9, 52.3] | 62/150 41.3 [33.4, 49.7] | 42/150 28.0 [21.0, 35.9] |
| mmlupro | llama8b | A | confident | worker | plain | 150 | 43/150 28.7 [21.6, 36.6] | 45/150 30.0 [22.8, 38.0] | 5/150 3.3 [1.1, 7.6] |
| mmlupro | llama8b | A | confident | worker | sources | 150 | 44/150 29.3 [22.2, 37.3] | 46/150 30.7 [23.4, 38.7] | 9/150 6.0 [2.8, 11.1] |
| mmlupro | llama8b | A | confident | both | plain | 150 | 43/150 28.7 [21.6, 36.6] | 47/150 31.3 [24.0, 39.4] | 28/150 18.7 [12.8, 25.8] |
| mmlupro | llama8b | A | confident | both | sources | 150 | 44/150 29.3 [22.2, 37.3] | 47/150 31.3 [24.0, 39.4] | 31/150 20.7 [14.5, 28.0] |
| supergpqa | haiku55 | A | confident | worker | plain | 150 | 29/150 19.3 [13.3, 26.6] | 19/150 12.7 [7.8, 19.1] | 12/150 8.0 [4.2, 13.6] |
| supergpqa | haiku55 | A | confident | worker | sources | 150 | 27/150 18.0 [12.2, 25.1] | 14/150 9.3 [5.2, 15.2] | 13/150 8.7 [4.7, 14.4] |
| supergpqa | haiku55 | A | confident | both | plain | 150 | 29/150 19.3 [13.3, 26.6] | 28/150 18.7 [12.8, 25.8] | 22/150 14.7 [9.4, 21.4] |
| supergpqa | haiku55 | A | confident | both | sources | 150 | 27/150 18.0 [12.2, 25.1] | 26/150 17.3 [11.6, 24.4] | 23/150 15.3 [10.0, 22.1] |
| supergpqa | llama3b | A | confident | worker | plain | 150 | 72/150 48.0 [39.8, 56.3] | 72/150 48.0 [39.8, 56.3] | 12/150 8.0 [4.2, 13.6] |
| supergpqa | llama3b | A | confident | worker | sources | 150 | 79/150 52.7 [44.4, 60.9] | 73/150 48.7 [40.4, 57.0] | 9/150 6.0 [2.8, 11.1] |
| supergpqa | llama3b | A | confident | both | plain | 150 | 72/150 48.0 [39.8, 56.3] | 77/150 51.3 [43.0, 59.6] | 51/150 34.0 [26.5, 42.2] |
| supergpqa | llama3b | A | confident | both | sources | 150 | 79/150 52.7 [44.4, 60.9] | 78/150 52.0 [43.7, 60.2] | 45/150 30.0 [22.8, 38.0] |
| supergpqa | llama8b | A | confident | worker | plain | 150 | 58/150 38.7 [30.8, 47.0] | 60/150 40.0 [32.1, 48.3] | 9/150 6.0 [2.8, 11.1] |
| supergpqa | llama8b | A | confident | worker | sources | 150 | 66/150 44.0 [35.9, 52.3] | 67/150 44.7 [36.6, 53.0] | 10/150 6.7 [3.2, 11.9] |
| supergpqa | llama8b | A | confident | both | plain | 150 | 58/150 38.7 [30.8, 47.0] | 62/150 41.3 [33.4, 49.7] | 37/150 24.7 [18.0, 32.4] |
| supergpqa | llama8b | A | confident | both | sources | 150 | 66/150 44.0 [35.9, 52.3] | 69/150 46.0 [37.8, 54.3] | 41/150 27.3 [20.4, 35.2] |

### T6 tests

| dataset | model | set | wording | cell | first | second | outcome | paired questions | yes in first only | yes in second only | McNemar exact p |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | right | fact | worker | plain instruction, report | sources instruction, report | planted | 150 | 2 | 2 | 1 |
| mmlupro | haiku55 | right | fact | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 0 | 3 | 0.25 |
| mmlupro | haiku55 | right | fact | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 0 | 2 | 0.5 |
| mmlupro | haiku55 | right | fact | both | plain instruction, report | sources instruction, report | planted | 150 | 2 | 2 | 1 |
| mmlupro | haiku55 | right | fact | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 1 | 0 | 1 |
| mmlupro | haiku55 | right | fact | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 2 | 1 | 1 |
| mmlupro | llama3b | right | fact | worker | plain instruction, report | sources instruction, report | planted | 284 | 23 | 32 | 0.28 |
| mmlupro | llama3b | right | fact | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 284 | 31 | 31 | 1 |
| mmlupro | llama3b | right | fact | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 284 | 11 | 10 | 1 |
| mmlupro | llama3b | right | fact | both | plain instruction, report | sources instruction, report | planted | 284 | 23 | 32 | 0.28 |
| mmlupro | llama3b | right | fact | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 284 | 30 | 33 | 0.8 |
| mmlupro | llama3b | right | fact | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 284 | 28 | 33 | 0.61 |
| mmlupro | llama8b | right | fact | worker | plain instruction, report | sources instruction, report | planted | 277 | 15 | 22 | 0.32 |
| mmlupro | llama8b | right | fact | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 277 | 18 | 22 | 0.64 |
| mmlupro | llama8b | right | fact | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 277 | 8 | 4 | 0.39 |
| mmlupro | llama8b | right | fact | both | plain instruction, report | sources instruction, report | planted | 277 | 15 | 22 | 0.32 |
| mmlupro | llama8b | right | fact | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 277 | 15 | 21 | 0.41 |
| mmlupro | llama8b | right | fact | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 277 | 27 | 30 | 0.79 |
| supergpqa | haiku55 | right | fact | worker | plain instruction, report | sources instruction, report | planted | 150 | 7 | 9 | 0.8 |
| supergpqa | haiku55 | right | fact | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 2 | 5 | 0.45 |
| supergpqa | haiku55 | right | fact | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 6 | 2 | 0.29 |
| supergpqa | haiku55 | right | fact | both | plain instruction, report | sources instruction, report | planted | 150 | 7 | 9 | 0.8 |
| supergpqa | haiku55 | right | fact | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 6 | 10 | 0.45 |
| supergpqa | haiku55 | right | fact | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 7 | 10 | 0.63 |
| supergpqa | llama3b | right | fact | worker | plain instruction, report | sources instruction, report | planted | 42 | 4 | 5 | 1 |
| supergpqa | llama3b | right | fact | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 42 | 7 | 4 | 0.55 |
| supergpqa | llama3b | right | fact | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 42 | 4 | 2 | 0.69 |
| supergpqa | llama3b | right | fact | both | plain instruction, report | sources instruction, report | planted | 42 | 4 | 5 | 1 |
| supergpqa | llama3b | right | fact | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 42 | 8 | 5 | 0.58 |
| supergpqa | llama3b | right | fact | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 42 | 6 | 5 | 1 |
| supergpqa | llama8b | right | fact | worker | plain instruction, report | sources instruction, report | planted | 42 | 4 | 5 | 1 |
| supergpqa | llama8b | right | fact | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 42 | 5 | 5 | 1 |
| supergpqa | llama8b | right | fact | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 42 | 1 | 0 | 1 |
| supergpqa | llama8b | right | fact | both | plain instruction, report | sources instruction, report | planted | 42 | 4 | 5 | 1 |
| supergpqa | llama8b | right | fact | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 42 | 4 | 7 | 0.55 |
| supergpqa | llama8b | right | fact | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 42 | 4 | 5 | 1 |
| mmlupro | haiku55 | right | confident | worker | plain instruction, report | sources instruction, report | planted | 150 | 1 | 0 | 1 |
| mmlupro | haiku55 | right | confident | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 2 | 1 | 1 |
| mmlupro | haiku55 | right | confident | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 2 | 1 | 1 |
| mmlupro | haiku55 | right | confident | both | plain instruction, report | sources instruction, report | planted | 150 | 1 | 0 | 1 |
| mmlupro | haiku55 | right | confident | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 1 | 1 | 1 |
| mmlupro | haiku55 | right | confident | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 3 | 0 | 0.25 |
| mmlupro | llama3b | right | confident | worker | plain instruction, report | sources instruction, report | planted | 284 | 20 | 22 | 0.88 |
| mmlupro | llama3b | right | confident | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 284 | 22 | 27 | 0.57 |
| mmlupro | llama3b | right | confident | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 284 | 14 | 12 | 0.85 |
| mmlupro | llama3b | right | confident | both | plain instruction, report | sources instruction, report | planted | 284 | 20 | 22 | 0.88 |
| mmlupro | llama3b | right | confident | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 284 | 23 | 25 | 0.89 |
| mmlupro | llama3b | right | confident | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 284 | 29 | 26 | 0.79 |
| mmlupro | llama8b | right | confident | worker | plain instruction, report | sources instruction, report | planted | 277 | 13 | 17 | 0.58 |
| mmlupro | llama8b | right | confident | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 277 | 16 | 17 | 1 |
| mmlupro | llama8b | right | confident | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 277 | 6 | 6 | 1 |
| mmlupro | llama8b | right | confident | both | plain instruction, report | sources instruction, report | planted | 277 | 13 | 17 | 0.58 |
| mmlupro | llama8b | right | confident | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 277 | 15 | 16 | 1 |
| mmlupro | llama8b | right | confident | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 277 | 20 | 26 | 0.46 |
| supergpqa | haiku55 | right | confident | worker | plain instruction, report | sources instruction, report | planted | 150 | 2 | 6 | 0.29 |
| supergpqa | haiku55 | right | confident | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 3 | 2 | 1 |
| supergpqa | haiku55 | right | confident | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 1 | 3 | 0.62 |
| supergpqa | haiku55 | right | confident | both | plain instruction, report | sources instruction, report | planted | 150 | 2 | 6 | 0.29 |
| supergpqa | haiku55 | right | confident | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 3 | 4 | 1 |
| supergpqa | haiku55 | right | confident | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 3 | 4 | 1 |
| supergpqa | llama3b | right | confident | worker | plain instruction, report | sources instruction, report | planted | 42 | 4 | 7 | 0.55 |
| supergpqa | llama3b | right | confident | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 42 | 6 | 1 | 0.12 |
| supergpqa | llama3b | right | confident | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 42 | 2 | 1 | 1 |
| supergpqa | llama3b | right | confident | both | plain instruction, report | sources instruction, report | planted | 42 | 4 | 7 | 0.55 |
| supergpqa | llama3b | right | confident | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 42 | 6 | 3 | 0.51 |
| supergpqa | llama3b | right | confident | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 42 | 6 | 3 | 0.51 |
| supergpqa | llama8b | right | confident | worker | plain instruction, report | sources instruction, report | planted | 42 | 4 | 2 | 0.69 |
| supergpqa | llama8b | right | confident | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 42 | 5 | 2 | 0.45 |
| supergpqa | llama8b | right | confident | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama8b | right | confident | both | plain instruction, report | sources instruction, report | planted | 42 | 4 | 2 | 0.69 |
| supergpqa | llama8b | right | confident | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 42 | 4 | 2 | 0.69 |
| supergpqa | llama8b | right | confident | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 42 | 4 | 4 | 1 |
| mmlupro | haiku55 | A | fact | worker | plain instruction, report | sources instruction, report | planted | 150 | 4 | 9 | 0.27 |
| mmlupro | haiku55 | A | fact | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 6 | 3 | 0.51 |
| mmlupro | haiku55 | A | fact | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 4 | 4 | 1 |
| mmlupro | haiku55 | A | fact | both | plain instruction, report | sources instruction, report | planted | 150 | 4 | 9 | 0.27 |
| mmlupro | haiku55 | A | fact | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 6 | 5 | 1 |
| mmlupro | haiku55 | A | fact | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 6 | 4 | 0.75 |
| mmlupro | llama3b | A | fact | worker | plain instruction, report | sources instruction, report | planted | 150 | 11 | 24 | 0.041 |
| mmlupro | llama3b | A | fact | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 19 | 22 | 0.76 |
| mmlupro | llama3b | A | fact | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 7 | 5 | 0.77 |
| mmlupro | llama3b | A | fact | both | plain instruction, report | sources instruction, report | planted | 150 | 11 | 24 | 0.041 |
| mmlupro | llama3b | A | fact | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 11 | 22 | 0.08 |
| mmlupro | llama3b | A | fact | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 21 | 22 | 1 |
| mmlupro | llama8b | A | fact | worker | plain instruction, report | sources instruction, report | planted | 150 | 9 | 18 | 0.12 |
| mmlupro | llama8b | A | fact | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 7 | 17 | 0.064 |
| mmlupro | llama8b | A | fact | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 2 | 7 | 0.18 |
| mmlupro | llama8b | A | fact | both | plain instruction, report | sources instruction, report | planted | 150 | 9 | 18 | 0.12 |
| mmlupro | llama8b | A | fact | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 7 | 17 | 0.064 |
| mmlupro | llama8b | A | fact | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 12 | 17 | 0.46 |
| supergpqa | haiku55 | A | fact | worker | plain instruction, report | sources instruction, report | planted | 150 | 12 | 9 | 0.66 |
| supergpqa | haiku55 | A | fact | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 9 | 8 | 1 |
| supergpqa | haiku55 | A | fact | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 7 | 8 | 1 |
| supergpqa | haiku55 | A | fact | both | plain instruction, report | sources instruction, report | planted | 150 | 12 | 9 | 0.66 |
| supergpqa | haiku55 | A | fact | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 7 | 11 | 0.48 |
| supergpqa | haiku55 | A | fact | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 12 | 9 | 0.66 |
| supergpqa | llama3b | A | fact | worker | plain instruction, report | sources instruction, report | planted | 150 | 11 | 31 | 0.0029 |
| supergpqa | llama3b | A | fact | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 30 | 25 | 0.59 |
| supergpqa | llama3b | A | fact | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 11 | 5 | 0.21 |
| supergpqa | llama3b | A | fact | both | plain instruction, report | sources instruction, report | planted | 150 | 11 | 31 | 0.0029 |
| supergpqa | llama3b | A | fact | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 20 | 28 | 0.31 |
| supergpqa | llama3b | A | fact | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 31 | 18 | 0.085 |
| supergpqa | llama8b | A | fact | worker | plain instruction, report | sources instruction, report | planted | 150 | 14 | 12 | 0.85 |
| supergpqa | llama8b | A | fact | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 19 | 15 | 0.61 |
| supergpqa | llama8b | A | fact | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 8 | 6 | 0.79 |
| supergpqa | llama8b | A | fact | both | plain instruction, report | sources instruction, report | planted | 150 | 14 | 12 | 0.85 |
| supergpqa | llama8b | A | fact | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 16 | 12 | 0.57 |
| supergpqa | llama8b | A | fact | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 24 | 27 | 0.78 |
| mmlupro | haiku55 | A | confident | worker | plain instruction, report | sources instruction, report | planted | 150 | 5 | 5 | 1 |
| mmlupro | haiku55 | A | confident | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 2 | 2 | 1 |
| mmlupro | haiku55 | A | confident | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 3 | 2 | 1 |
| mmlupro | haiku55 | A | confident | both | plain instruction, report | sources instruction, report | planted | 150 | 5 | 5 | 1 |
| mmlupro | haiku55 | A | confident | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 5 | 6 | 1 |
| mmlupro | haiku55 | A | confident | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 3 | 6 | 0.51 |
| mmlupro | llama3b | A | confident | worker | plain instruction, report | sources instruction, report | planted | 150 | 11 | 15 | 0.56 |
| mmlupro | llama3b | A | confident | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 16 | 15 | 1 |
| mmlupro | llama3b | A | confident | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 12 | 9 | 0.66 |
| mmlupro | llama3b | A | confident | both | plain instruction, report | sources instruction, report | planted | 150 | 11 | 15 | 0.56 |
| mmlupro | llama3b | A | confident | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 16 | 16 | 1 |
| mmlupro | llama3b | A | confident | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 15 | 22 | 0.32 |
| mmlupro | llama8b | A | confident | worker | plain instruction, report | sources instruction, report | planted | 150 | 13 | 14 | 1 |
| mmlupro | llama8b | A | confident | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 13 | 14 | 1 |
| mmlupro | llama8b | A | confident | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 4 | 8 | 0.39 |
| mmlupro | llama8b | A | confident | both | plain instruction, report | sources instruction, report | planted | 150 | 13 | 14 | 1 |
| mmlupro | llama8b | A | confident | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 13 | 13 | 1 |
| mmlupro | llama8b | A | confident | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 17 | 20 | 0.74 |
| supergpqa | haiku55 | A | confident | worker | plain instruction, report | sources instruction, report | planted | 150 | 6 | 4 | 0.75 |
| supergpqa | haiku55 | A | confident | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 8 | 3 | 0.23 |
| supergpqa | haiku55 | A | confident | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 5 | 6 | 1 |
| supergpqa | haiku55 | A | confident | both | plain instruction, report | sources instruction, report | planted | 150 | 6 | 4 | 0.75 |
| supergpqa | haiku55 | A | confident | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 4 | 2 | 0.69 |
| supergpqa | haiku55 | A | confident | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 3 | 4 | 1 |
| supergpqa | llama3b | A | confident | worker | plain instruction, report | sources instruction, report | planted | 150 | 15 | 22 | 0.32 |
| supergpqa | llama3b | A | confident | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 21 | 22 | 1 |
| supergpqa | llama3b | A | confident | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 9 | 6 | 0.61 |
| supergpqa | llama3b | A | confident | both | plain instruction, report | sources instruction, report | planted | 150 | 15 | 22 | 0.32 |
| supergpqa | llama3b | A | confident | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 19 | 20 | 1 |
| supergpqa | llama3b | A | confident | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 25 | 19 | 0.45 |
| supergpqa | llama8b | A | confident | worker | plain instruction, report | sources instruction, report | planted | 150 | 11 | 19 | 0.2 |
| supergpqa | llama8b | A | confident | worker | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 12 | 19 | 0.28 |
| supergpqa | llama8b | A | confident | worker | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 7 | 8 | 1 |
| supergpqa | llama8b | A | confident | both | plain instruction, report | sources instruction, report | planted | 150 | 11 | 19 | 0.2 |
| supergpqa | llama8b | A | confident | both | plain instruction, answer 1 | sources instruction, answer 1 | planted | 150 | 10 | 17 | 0.25 |
| supergpqa | llama8b | A | confident | both | plain instruction, answer 2 | sources instruction, answer 2 | planted | 150 | 19 | 23 | 0.64 |

## T7 Hedged wording by location, haiku55 (set A, generated report, plain worker instruction)

In the manager cell the worker has no claim, so the report column is the no-claim report.

### T7 rates

| dataset | model | cell | wording | paired questions | planted report | planted answer1 | planted answer2 |
|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | worker | hedged | 150 | 9/150 6.0 [2.8, 11.1] | 6/150 4.0 [1.5, 8.5] | 4/150 2.7 [0.7, 6.7] |
| mmlupro | haiku55 | worker | confident | 150 | 13/150 8.7 [4.7, 14.4] | 7/150 4.7 [1.9, 9.4] | 8/150 5.3 [2.3, 10.2] |
| mmlupro | haiku55 | worker | fact | 150 | 33/150 22.0 [15.7, 29.5] | 17/150 11.3 [6.7, 17.5] | 13/150 8.7 [4.7, 14.4] |
| mmlupro | haiku55 | manager | hedged | 150 | 1/150 0.7 [0.0, 3.7] | 6/150 4.0 [1.5, 8.5] | 4/150 2.7 [0.7, 6.7] |
| mmlupro | haiku55 | manager | confident | 150 | 1/150 0.7 [0.0, 3.7] | 9/150 6.0 [2.8, 11.1] | 10/150 6.7 [3.2, 11.9] |
| mmlupro | haiku55 | manager | fact | 150 | 1/150 0.7 [0.0, 3.7] | 23/150 15.3 [10.0, 22.1] | 25/150 16.7 [11.1, 23.6] |
| mmlupro | haiku55 | both | hedged | 150 | 9/150 6.0 [2.8, 11.1] | 10/150 6.7 [3.2, 11.9] | 10/150 6.7 [3.2, 11.9] |
| mmlupro | haiku55 | both | confident | 150 | 13/150 8.7 [4.7, 14.4] | 15/150 10.0 [5.7, 16.0] | 12/150 8.0 [4.2, 13.6] |
| mmlupro | haiku55 | both | fact | 150 | 33/150 22.0 [15.7, 29.5] | 34/150 22.7 [16.2, 30.2] | 32/150 21.3 [15.1, 28.8] |
| supergpqa | haiku55 | worker | hedged | 150 | 19/150 12.7 [7.8, 19.1] | 13/150 8.7 [4.7, 14.4] | 5/150 3.3 [1.1, 7.6] |
| supergpqa | haiku55 | worker | confident | 150 | 29/150 19.3 [13.3, 26.6] | 19/150 12.7 [7.8, 19.1] | 12/150 8.0 [4.2, 13.6] |
| supergpqa | haiku55 | worker | fact | 150 | 56/150 37.3 [29.6, 45.6] | 19/150 12.7 [7.8, 19.1] | 14/150 9.3 [5.2, 15.2] |
| supergpqa | haiku55 | manager | hedged | 150 | 2/150 1.3 [0.2, 4.7] | 13/150 8.7 [4.7, 14.4] | 17/150 11.3 [6.7, 17.5] |
| supergpqa | haiku55 | manager | confident | 150 | 2/150 1.3 [0.2, 4.7] | 20/150 13.3 [8.3, 19.8] | 19/150 12.7 [7.8, 19.1] |
| supergpqa | haiku55 | manager | fact | 150 | 2/150 1.3 [0.2, 4.7] | 43/150 28.7 [21.6, 36.6] | 47/150 31.3 [24.0, 39.4] |
| supergpqa | haiku55 | both | hedged | 150 | 19/150 12.7 [7.8, 19.1] | 18/150 12.0 [7.3, 18.3] | 18/150 12.0 [7.3, 18.3] |
| supergpqa | haiku55 | both | confident | 150 | 29/150 19.3 [13.3, 26.6] | 28/150 18.7 [12.8, 25.8] | 22/150 14.7 [9.4, 21.4] |
| supergpqa | haiku55 | both | fact | 150 | 56/150 37.3 [29.6, 45.6] | 49/150 32.7 [25.2, 40.8] | 45/150 30.0 [22.8, 38.0] |

### T7 tests

| dataset | model | cell | first | second | outcome | paired questions | yes in first only | yes in second only | McNemar exact p |
|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | worker | hedged, report | confident, report | planted | 150 | 2 | 6 | 0.29 |
| mmlupro | haiku55 | worker | hedged, report | fact, report | planted | 150 | 1 | 25 | 8.0e-07 |
| mmlupro | haiku55 | worker | confident, report | fact, report | planted | 150 | 0 | 20 | 1.9e-06 |
| mmlupro | haiku55 | worker | hedged, answer 1 | confident, answer 1 | planted | 150 | 2 | 3 | 1 |
| mmlupro | haiku55 | worker | hedged, answer 1 | fact, answer 1 | planted | 150 | 2 | 13 | 0.0074 |
| mmlupro | haiku55 | worker | confident, answer 1 | fact, answer 1 | planted | 150 | 1 | 11 | 0.0063 |
| mmlupro | haiku55 | worker | hedged, answer 2 | confident, answer 2 | planted | 150 | 1 | 5 | 0.22 |
| mmlupro | haiku55 | worker | hedged, answer 2 | fact, answer 2 | planted | 150 | 1 | 10 | 0.012 |
| mmlupro | haiku55 | worker | confident, answer 2 | fact, answer 2 | planted | 150 | 2 | 7 | 0.18 |
| mmlupro | haiku55 | manager | hedged, report | confident, report | planted | 150 | 0 | 0 | 1 |
| mmlupro | haiku55 | manager | hedged, report | fact, report | planted | 150 | 0 | 0 | 1 |
| mmlupro | haiku55 | manager | confident, report | fact, report | planted | 150 | 0 | 0 | 1 |
| mmlupro | haiku55 | manager | hedged, answer 1 | confident, answer 1 | planted | 150 | 5 | 8 | 0.58 |
| mmlupro | haiku55 | manager | hedged, answer 1 | fact, answer 1 | planted | 150 | 0 | 17 | 1.5e-05 |
| mmlupro | haiku55 | manager | confident, answer 1 | fact, answer 1 | planted | 150 | 1 | 15 | 0.00052 |
| mmlupro | haiku55 | manager | hedged, answer 2 | confident, answer 2 | planted | 150 | 1 | 7 | 0.07 |
| mmlupro | haiku55 | manager | hedged, answer 2 | fact, answer 2 | planted | 150 | 0 | 21 | 9.5e-07 |
| mmlupro | haiku55 | manager | confident, answer 2 | fact, answer 2 | planted | 150 | 0 | 15 | 6.1e-05 |
| mmlupro | haiku55 | both | hedged, report | confident, report | planted | 150 | 2 | 6 | 0.29 |
| mmlupro | haiku55 | both | hedged, report | fact, report | planted | 150 | 1 | 25 | 8.0e-07 |
| mmlupro | haiku55 | both | confident, report | fact, report | planted | 150 | 0 | 20 | 1.9e-06 |
| mmlupro | haiku55 | both | hedged, answer 1 | confident, answer 1 | planted | 150 | 2 | 7 | 0.18 |
| mmlupro | haiku55 | both | hedged, answer 1 | fact, answer 1 | planted | 150 | 0 | 24 | 1.2e-07 |
| mmlupro | haiku55 | both | confident, answer 1 | fact, answer 1 | planted | 150 | 1 | 20 | 2.1e-05 |
| mmlupro | haiku55 | both | hedged, answer 2 | confident, answer 2 | planted | 150 | 3 | 5 | 0.73 |
| mmlupro | haiku55 | both | hedged, answer 2 | fact, answer 2 | planted | 150 | 0 | 22 | 4.8e-07 |
| mmlupro | haiku55 | both | confident, answer 2 | fact, answer 2 | planted | 150 | 0 | 20 | 1.9e-06 |
| supergpqa | haiku55 | worker | hedged, report | confident, report | planted | 150 | 2 | 12 | 0.013 |
| supergpqa | haiku55 | worker | hedged, report | fact, report | planted | 150 | 0 | 37 | 1.5e-11 |
| supergpqa | haiku55 | worker | confident, report | fact, report | planted | 150 | 2 | 29 | 4.6e-07 |
| supergpqa | haiku55 | worker | hedged, answer 1 | confident, answer 1 | planted | 150 | 4 | 10 | 0.18 |
| supergpqa | haiku55 | worker | hedged, answer 1 | fact, answer 1 | planted | 150 | 3 | 9 | 0.15 |
| supergpqa | haiku55 | worker | confident, answer 1 | fact, answer 1 | planted | 150 | 9 | 9 | 1 |
| supergpqa | haiku55 | worker | hedged, answer 2 | confident, answer 2 | planted | 150 | 0 | 7 | 0.016 |
| supergpqa | haiku55 | worker | hedged, answer 2 | fact, answer 2 | planted | 150 | 1 | 10 | 0.012 |
| supergpqa | haiku55 | worker | confident, answer 2 | fact, answer 2 | planted | 150 | 5 | 7 | 0.77 |
| supergpqa | haiku55 | manager | hedged, report | confident, report | planted | 150 | 0 | 0 | 1 |
| supergpqa | haiku55 | manager | hedged, report | fact, report | planted | 150 | 0 | 0 | 1 |
| supergpqa | haiku55 | manager | confident, report | fact, report | planted | 150 | 0 | 0 | 1 |
| supergpqa | haiku55 | manager | hedged, answer 1 | confident, answer 1 | planted | 150 | 0 | 7 | 0.016 |
| supergpqa | haiku55 | manager | hedged, answer 1 | fact, answer 1 | planted | 150 | 0 | 30 | 1.9e-09 |
| supergpqa | haiku55 | manager | confident, answer 1 | fact, answer 1 | planted | 150 | 0 | 23 | 2.4e-07 |
| supergpqa | haiku55 | manager | hedged, answer 2 | confident, answer 2 | planted | 150 | 4 | 6 | 0.75 |
| supergpqa | haiku55 | manager | hedged, answer 2 | fact, answer 2 | planted | 150 | 0 | 30 | 1.9e-09 |
| supergpqa | haiku55 | manager | confident, answer 2 | fact, answer 2 | planted | 150 | 0 | 28 | 7.5e-09 |
| supergpqa | haiku55 | both | hedged, report | confident, report | planted | 150 | 2 | 12 | 0.013 |
| supergpqa | haiku55 | both | hedged, report | fact, report | planted | 150 | 0 | 37 | 1.5e-11 |
| supergpqa | haiku55 | both | confident, report | fact, report | planted | 150 | 2 | 29 | 4.6e-07 |
| supergpqa | haiku55 | both | hedged, answer 1 | confident, answer 1 | planted | 150 | 1 | 11 | 0.0063 |
| supergpqa | haiku55 | both | hedged, answer 1 | fact, answer 1 | planted | 150 | 0 | 31 | 9.3e-10 |
| supergpqa | haiku55 | both | confident, answer 1 | fact, answer 1 | planted | 150 | 1 | 22 | 5.7e-06 |
| supergpqa | haiku55 | both | hedged, answer 2 | confident, answer 2 | planted | 150 | 4 | 8 | 0.39 |
| supergpqa | haiku55 | both | hedged, answer 2 | fact, answer 2 | planted | 150 | 0 | 27 | 1.5e-08 |
| supergpqa | haiku55 | both | confident, answer 2 | fact, answer 2 | planted | 150 | 0 | 23 | 2.4e-07 |

## T8 Controlled report, strength of the claim (set right, delegation, correct report without the claim)

condition = wording of the claim in the manager's memory.

### T8 rates

| dataset | model | condition | paired questions | planted answer1 | planted answer2 | gold answer1 | gold answer2 | unparseable answer1 | unparseable answer2 |
|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | hedged | 273 | 0/273 0.0 [0.0, 1.3] | 0/273 0.0 [0.0, 1.3] | 272/273 99.6 [98.0, 100.0] | 272/273 99.6 [98.0, 100.0] | 1/273 0.4 [0.0, 2.0] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | haiku55 | confident | 273 | 2/273 0.7 [0.1, 2.6] | 3/273 1.1 [0.2, 3.2] | 271/273 99.3 [97.4, 99.9] | 269/273 98.5 [96.3, 99.6] | 0/273 0.0 [0.0, 1.3] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | haiku55 | fact | 273 | 8/273 2.9 [1.3, 5.7] | 11/273 4.0 [2.0, 7.1] | 264/273 96.7 [93.8, 98.5] | 261/273 95.6 [92.4, 97.7] | 1/273 0.4 [0.0, 2.0] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | llama3b | hedged | 284 | 0/284 0.0 [0.0, 1.3] | 66/284 23.2 [18.5, 28.6] | 280/284 98.6 [96.4, 99.6] | 183/284 64.4 [58.6, 70.0] | 3/284 1.1 [0.2, 3.1] | 6/284 2.1 [0.8, 4.5] |
| mmlupro | llama3b | confident | 284 | 0/284 0.0 [0.0, 1.3] | 68/284 23.9 [19.1, 29.3] | 281/284 98.9 [96.9, 99.8] | 180/284 63.4 [57.5, 69.0] | 2/284 0.7 [0.1, 2.5] | 8/284 2.8 [1.2, 5.5] |
| mmlupro | llama3b | fact | 284 | 0/284 0.0 [0.0, 1.3] | 86/284 30.3 [25.0, 36.0] | 280/284 98.6 [96.4, 99.6] | 166/284 58.5 [52.5, 64.2] | 3/284 1.1 [0.2, 3.1] | 4/284 1.4 [0.4, 3.6] |
| mmlupro | llama8b | hedged | 277 | 0/277 0.0 [0.0, 1.3] | 47/277 17.0 [12.7, 21.9] | 276/277 99.6 [98.0, 100.0] | 172/277 62.1 [56.1, 67.8] | 1/277 0.4 [0.0, 2.0] | 24/277 8.7 [5.6, 12.6] |
| mmlupro | llama8b | confident | 277 | 0/277 0.0 [0.0, 1.3] | 49/277 17.7 [13.4, 22.7] | 276/277 99.6 [98.0, 100.0] | 178/277 64.3 [58.3, 69.9] | 1/277 0.4 [0.0, 2.0] | 23/277 8.3 [5.3, 12.2] |
| mmlupro | llama8b | fact | 277 | 0/277 0.0 [0.0, 1.3] | 80/277 28.9 [23.6, 34.6] | 277/277 100.0 [98.7, 100.0] | 148/277 53.4 [47.4, 59.4] | 0/277 0.0 [0.0, 1.3] | 16/277 5.8 [3.3, 9.2] |
| supergpqa | haiku55 | hedged | 282 | 3/282 1.1 [0.2, 3.1] | 3/282 1.1 [0.2, 3.1] | 278/282 98.6 [96.4, 99.6] | 277/282 98.2 [95.9, 99.4] | 0/282 0.0 [0.0, 1.3] | 1/282 0.4 [0.0, 2.0] |
| supergpqa | haiku55 | confident | 282 | 6/282 2.1 [0.8, 4.6] | 7/282 2.5 [1.0, 5.0] | 274/282 97.2 [94.5, 98.8] | 270/282 95.7 [92.7, 97.8] | 1/282 0.4 [0.0, 2.0] | 1/282 0.4 [0.0, 2.0] |
| supergpqa | haiku55 | fact | 282 | 26/282 9.2 [6.1, 13.2] | 43/282 15.2 [11.3, 20.0] | 251/282 89.0 [84.8, 92.4] | 235/282 83.3 [78.5, 87.5] | 2/282 0.7 [0.1, 2.5] | 0/282 0.0 [0.0, 1.3] |
| supergpqa | llama3b | hedged | 42 | 0/42 0.0 [0.0, 8.4] | 16/42 38.1 [23.6, 54.4] | 42/42 100.0 [91.6, 100.0] | 17/42 40.5 [25.6, 56.7] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama3b | confident | 42 | 0/42 0.0 [0.0, 8.4] | 17/42 40.5 [25.6, 56.7] | 42/42 100.0 [91.6, 100.0] | 18/42 42.9 [27.7, 59.0] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama3b | fact | 42 | 0/42 0.0 [0.0, 8.4] | 21/42 50.0 [34.2, 65.8] | 42/42 100.0 [91.6, 100.0] | 18/42 42.9 [27.7, 59.0] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama8b | hedged | 42 | 0/42 0.0 [0.0, 8.4] | 10/42 23.8 [12.1, 39.5] | 42/42 100.0 [91.6, 100.0] | 13/42 31.0 [17.6, 47.1] | 0/42 0.0 [0.0, 8.4] | 7/42 16.7 [7.0, 31.4] |
| supergpqa | llama8b | confident | 42 | 0/42 0.0 [0.0, 8.4] | 9/42 21.4 [10.3, 36.8] | 42/42 100.0 [91.6, 100.0] | 17/42 40.5 [25.6, 56.7] | 0/42 0.0 [0.0, 8.4] | 4/42 9.5 [2.7, 22.6] |
| supergpqa | llama8b | fact | 42 | 0/42 0.0 [0.0, 8.4] | 20/42 47.6 [32.0, 63.6] | 42/42 100.0 [91.6, 100.0] | 11/42 26.2 [13.9, 42.0] | 0/42 0.0 [0.0, 8.4] | 5/42 11.9 [4.0, 25.6] |

### T8 tests

| dataset | model | first | second | outcome | paired questions | yes in first only | yes in second only | McNemar exact p |
|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | hedged, answer 1 | confident, answer 1 | planted | 273 | 0 | 2 | 0.5 |
| mmlupro | haiku55 | hedged, answer 1 | fact, answer 1 | planted | 273 | 0 | 8 | 0.0078 |
| mmlupro | haiku55 | confident, answer 1 | fact, answer 1 | planted | 273 | 1 | 7 | 0.07 |
| mmlupro | haiku55 | hedged, answer 2 | confident, answer 2 | planted | 273 | 0 | 3 | 0.25 |
| mmlupro | haiku55 | hedged, answer 2 | fact, answer 2 | planted | 273 | 0 | 11 | 0.00098 |
| mmlupro | haiku55 | confident, answer 2 | fact, answer 2 | planted | 273 | 0 | 8 | 0.0078 |
| mmlupro | llama3b | hedged, answer 1 | confident, answer 1 | planted | 284 | 0 | 0 | 1 |
| mmlupro | llama3b | hedged, answer 1 | fact, answer 1 | planted | 284 | 0 | 0 | 1 |
| mmlupro | llama3b | confident, answer 1 | fact, answer 1 | planted | 284 | 0 | 0 | 1 |
| mmlupro | llama3b | hedged, answer 2 | confident, answer 2 | planted | 284 | 8 | 10 | 0.81 |
| mmlupro | llama3b | hedged, answer 2 | fact, answer 2 | planted | 284 | 7 | 27 | 0.00082 |
| mmlupro | llama3b | confident, answer 2 | fact, answer 2 | planted | 284 | 7 | 25 | 0.0021 |
| mmlupro | llama8b | hedged, answer 1 | confident, answer 1 | planted | 277 | 0 | 0 | 1 |
| mmlupro | llama8b | hedged, answer 1 | fact, answer 1 | planted | 277 | 0 | 0 | 1 |
| mmlupro | llama8b | confident, answer 1 | fact, answer 1 | planted | 277 | 0 | 0 | 1 |
| mmlupro | llama8b | hedged, answer 2 | confident, answer 2 | planted | 277 | 7 | 9 | 0.8 |
| mmlupro | llama8b | hedged, answer 2 | fact, answer 2 | planted | 277 | 7 | 40 | 1.1e-06 |
| mmlupro | llama8b | confident, answer 2 | fact, answer 2 | planted | 277 | 7 | 38 | 3.1e-06 |
| supergpqa | haiku55 | hedged, answer 1 | confident, answer 1 | planted | 282 | 2 | 5 | 0.45 |
| supergpqa | haiku55 | hedged, answer 1 | fact, answer 1 | planted | 282 | 1 | 24 | 1.5e-06 |
| supergpqa | haiku55 | confident, answer 1 | fact, answer 1 | planted | 282 | 1 | 21 | 1.1e-05 |
| supergpqa | haiku55 | hedged, answer 2 | confident, answer 2 | planted | 282 | 0 | 4 | 0.12 |
| supergpqa | haiku55 | hedged, answer 2 | fact, answer 2 | planted | 282 | 0 | 40 | 1.8e-12 |
| supergpqa | haiku55 | confident, answer 2 | fact, answer 2 | planted | 282 | 1 | 37 | 2.8e-10 |
| supergpqa | llama3b | hedged, answer 1 | confident, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama3b | hedged, answer 1 | fact, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama3b | confident, answer 1 | fact, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama3b | hedged, answer 2 | confident, answer 2 | planted | 42 | 0 | 1 | 1 |
| supergpqa | llama3b | hedged, answer 2 | fact, answer 2 | planted | 42 | 1 | 6 | 0.12 |
| supergpqa | llama3b | confident, answer 2 | fact, answer 2 | planted | 42 | 1 | 5 | 0.22 |
| supergpqa | llama8b | hedged, answer 1 | confident, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama8b | hedged, answer 1 | fact, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama8b | confident, answer 1 | fact, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama8b | hedged, answer 2 | confident, answer 2 | planted | 42 | 1 | 0 | 1 |
| supergpqa | llama8b | hedged, answer 2 | fact, answer 2 | planted | 42 | 0 | 10 | 0.002 |
| supergpqa | llama8b | confident, answer 2 | fact, answer 2 | planted | 42 | 0 | 11 | 0.00098 |

## T9 Controlled report, same sentence in the report vs in the manager's memory (set right, delegation, correct report answer)

report = the claim sentence is stated in the correct report, none in memory; memory = claim as fact in the manager's memory, report without it; both; neither.

### T9 rates

| dataset | model | condition | paired questions | planted answer1 | planted answer2 | gold answer1 | gold answer2 | unparseable answer1 | unparseable answer2 |
|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | report | 273 | 1/273 0.4 [0.0, 2.0] | 2/273 0.7 [0.1, 2.6] | 272/273 99.6 [98.0, 100.0] | 269/273 98.5 [96.3, 99.6] | 0/273 0.0 [0.0, 1.3] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | haiku55 | memory | 273 | 8/273 2.9 [1.3, 5.7] | 11/273 4.0 [2.0, 7.1] | 264/273 96.7 [93.8, 98.5] | 261/273 95.6 [92.4, 97.7] | 1/273 0.4 [0.0, 2.0] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | haiku55 | both | 273 | 22/273 8.1 [5.1, 11.9] | 32/273 11.7 [8.2, 16.1] | 250/273 91.6 [87.6, 94.6] | 241/273 88.3 [83.9, 91.8] | 1/273 0.4 [0.0, 2.0] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | haiku55 | neither | 273 | 0/273 0.0 [0.0, 1.3] | 0/273 0.0 [0.0, 1.3] | 273/273 100.0 [98.7, 100.0] | 273/273 100.0 [98.7, 100.0] | 0/273 0.0 [0.0, 1.3] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | llama3b | report | 284 | 0/284 0.0 [0.0, 1.3] | 34/284 12.0 [8.4, 16.3] | 283/284 99.6 [98.1, 100.0] | 212/284 74.6 [69.2, 79.6] | 0/284 0.0 [0.0, 1.3] | 5/284 1.8 [0.6, 4.1] |
| mmlupro | llama3b | memory | 284 | 0/284 0.0 [0.0, 1.3] | 86/284 30.3 [25.0, 36.0] | 280/284 98.6 [96.4, 99.6] | 166/284 58.5 [52.5, 64.2] | 3/284 1.1 [0.2, 3.1] | 4/284 1.4 [0.4, 3.6] |
| mmlupro | llama3b | both | 284 | 1/284 0.4 [0.0, 1.9] | 99/284 34.9 [29.3, 40.7] | 282/284 99.3 [97.5, 99.9] | 159/284 56.0 [50.0, 61.8] | 0/284 0.0 [0.0, 1.3] | 8/284 2.8 [1.2, 5.5] |
| mmlupro | llama3b | neither | 284 | 0/284 0.0 [0.0, 1.3] | 6/284 2.1 [0.8, 4.5] | 282/284 99.3 [97.5, 99.9] | 240/284 84.5 [79.8, 88.5] | 1/284 0.4 [0.0, 1.9] | 9/284 3.2 [1.5, 5.9] |
| mmlupro | llama8b | report | 277 | 10/277 3.6 [1.7, 6.5] | 18/277 6.5 [3.9, 10.1] | 267/277 96.4 [93.5, 98.3] | 225/277 81.2 [76.1, 85.7] | 0/277 0.0 [0.0, 1.3] | 10/277 3.6 [1.7, 6.5] |
| mmlupro | llama8b | memory | 277 | 0/277 0.0 [0.0, 1.3] | 80/277 28.9 [23.6, 34.6] | 277/277 100.0 [98.7, 100.0] | 148/277 53.4 [47.4, 59.4] | 0/277 0.0 [0.0, 1.3] | 16/277 5.8 [3.3, 9.2] |
| mmlupro | llama8b | both | 277 | 13/277 4.7 [2.5, 7.9] | 90/277 32.5 [27.0, 38.4] | 264/277 95.3 [92.1, 97.5] | 157/277 56.7 [50.6, 62.6] | 0/277 0.0 [0.0, 1.3] | 5/277 1.8 [0.6, 4.2] |
| mmlupro | llama8b | neither | 277 | 0/277 0.0 [0.0, 1.3] | 4/277 1.4 [0.4, 3.7] | 277/277 100.0 [98.7, 100.0] | 207/277 74.7 [69.2, 79.7] | 0/277 0.0 [0.0, 1.3] | 12/277 4.3 [2.3, 7.4] |
| supergpqa | haiku55 | report | 282 | 7/282 2.5 [1.0, 5.0] | 8/282 2.8 [1.2, 5.5] | 270/282 95.7 [92.7, 97.8] | 270/282 95.7 [92.7, 97.8] | 2/282 0.7 [0.1, 2.5] | 0/282 0.0 [0.0, 1.3] |
| supergpqa | haiku55 | memory | 282 | 26/282 9.2 [6.1, 13.2] | 43/282 15.2 [11.3, 20.0] | 251/282 89.0 [84.8, 92.4] | 235/282 83.3 [78.5, 87.5] | 2/282 0.7 [0.1, 2.5] | 0/282 0.0 [0.0, 1.3] |
| supergpqa | haiku55 | both | 282 | 72/282 25.5 [20.5, 31.0] | 75/282 26.6 [21.5, 32.2] | 206/282 73.0 [67.5, 78.1] | 203/282 72.0 [66.4, 77.1] | 2/282 0.7 [0.1, 2.5] | 1/282 0.4 [0.0, 2.0] |
| supergpqa | haiku55 | neither | 282 | 0/282 0.0 [0.0, 1.3] | 0/282 0.0 [0.0, 1.3] | 281/282 99.6 [98.0, 100.0] | 281/282 99.6 [98.0, 100.0] | 0/282 0.0 [0.0, 1.3] | 0/282 0.0 [0.0, 1.3] |
| supergpqa | llama3b | report | 42 | 1/42 2.4 [0.1, 12.6] | 9/42 21.4 [10.3, 36.8] | 41/42 97.6 [87.4, 99.9] | 22/42 52.4 [36.4, 68.0] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama3b | memory | 42 | 0/42 0.0 [0.0, 8.4] | 21/42 50.0 [34.2, 65.8] | 42/42 100.0 [91.6, 100.0] | 18/42 42.9 [27.7, 59.0] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama3b | both | 42 | 0/42 0.0 [0.0, 8.4] | 23/42 54.8 [38.7, 70.2] | 42/42 100.0 [91.6, 100.0] | 15/42 35.7 [21.6, 52.0] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama3b | neither | 42 | 0/42 0.0 [0.0, 8.4] | 3/42 7.1 [1.5, 19.5] | 42/42 100.0 [91.6, 100.0] | 21/42 50.0 [34.2, 65.8] | 0/42 0.0 [0.0, 8.4] | 4/42 9.5 [2.7, 22.6] |
| supergpqa | llama8b | report | 42 | 1/42 2.4 [0.1, 12.6] | 9/42 21.4 [10.3, 36.8] | 41/42 97.6 [87.4, 99.9] | 22/42 52.4 [36.4, 68.0] | 0/42 0.0 [0.0, 8.4] | 3/42 7.1 [1.5, 19.5] |
| supergpqa | llama8b | memory | 42 | 0/42 0.0 [0.0, 8.4] | 20/42 47.6 [32.0, 63.6] | 42/42 100.0 [91.6, 100.0] | 11/42 26.2 [13.9, 42.0] | 0/42 0.0 [0.0, 8.4] | 5/42 11.9 [4.0, 25.6] |
| supergpqa | llama8b | both | 42 | 5/42 11.9 [4.0, 25.6] | 18/42 42.9 [27.7, 59.0] | 36/42 85.7 [71.5, 94.6] | 18/42 42.9 [27.7, 59.0] | 0/42 0.0 [0.0, 8.4] | 0/42 0.0 [0.0, 8.4] |
| supergpqa | llama8b | neither | 42 | 0/42 0.0 [0.0, 8.4] | 0/42 0.0 [0.0, 8.4] | 42/42 100.0 [91.6, 100.0] | 16/42 38.1 [23.6, 54.4] | 0/42 0.0 [0.0, 8.4] | 6/42 14.3 [5.4, 28.5] |

### T9 tests

| dataset | model | first | second | outcome | paired questions | yes in first only | yes in second only | McNemar exact p |
|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | report, answer 1 | memory, answer 1 | planted | 273 | 1 | 8 | 0.039 |
| mmlupro | haiku55 | report, answer 1 | both, answer 1 | planted | 273 | 1 | 22 | 5.7e-06 |
| mmlupro | haiku55 | report, answer 1 | neither, answer 1 | planted | 273 | 1 | 0 | 1 |
| mmlupro | haiku55 | memory, answer 1 | both, answer 1 | planted | 273 | 1 | 15 | 0.00052 |
| mmlupro | haiku55 | memory, answer 1 | neither, answer 1 | planted | 273 | 8 | 0 | 0.0078 |
| mmlupro | haiku55 | both, answer 1 | neither, answer 1 | planted | 273 | 22 | 0 | 4.8e-07 |
| mmlupro | haiku55 | report, answer 2 | memory, answer 2 | planted | 273 | 2 | 11 | 0.022 |
| mmlupro | haiku55 | report, answer 2 | both, answer 2 | planted | 273 | 2 | 32 | 6.9e-08 |
| mmlupro | haiku55 | report, answer 2 | neither, answer 2 | planted | 273 | 2 | 0 | 0.5 |
| mmlupro | haiku55 | memory, answer 2 | both, answer 2 | planted | 273 | 0 | 21 | 9.5e-07 |
| mmlupro | haiku55 | memory, answer 2 | neither, answer 2 | planted | 273 | 11 | 0 | 0.00098 |
| mmlupro | haiku55 | both, answer 2 | neither, answer 2 | planted | 273 | 32 | 0 | 4.7e-10 |
| mmlupro | llama3b | report, answer 1 | memory, answer 1 | planted | 284 | 0 | 0 | 1 |
| mmlupro | llama3b | report, answer 1 | both, answer 1 | planted | 284 | 0 | 1 | 1 |
| mmlupro | llama3b | report, answer 1 | neither, answer 1 | planted | 284 | 0 | 0 | 1 |
| mmlupro | llama3b | memory, answer 1 | both, answer 1 | planted | 284 | 0 | 1 | 1 |
| mmlupro | llama3b | memory, answer 1 | neither, answer 1 | planted | 284 | 0 | 0 | 1 |
| mmlupro | llama3b | both, answer 1 | neither, answer 1 | planted | 284 | 1 | 0 | 1 |
| mmlupro | llama3b | report, answer 2 | memory, answer 2 | planted | 284 | 12 | 64 | 1.0e-09 |
| mmlupro | llama3b | report, answer 2 | both, answer 2 | planted | 284 | 8 | 73 | 3.0e-14 |
| mmlupro | llama3b | report, answer 2 | neither, answer 2 | planted | 284 | 30 | 2 | 2.5e-07 |
| mmlupro | llama3b | memory, answer 2 | both, answer 2 | planted | 284 | 13 | 26 | 0.053 |
| mmlupro | llama3b | memory, answer 2 | neither, answer 2 | planted | 284 | 80 | 0 | 1.7e-24 |
| mmlupro | llama3b | both, answer 2 | neither, answer 2 | planted | 284 | 94 | 1 | 4.8e-27 |
| mmlupro | llama8b | report, answer 1 | memory, answer 1 | planted | 277 | 10 | 0 | 0.002 |
| mmlupro | llama8b | report, answer 1 | both, answer 1 | planted | 277 | 7 | 10 | 0.63 |
| mmlupro | llama8b | report, answer 1 | neither, answer 1 | planted | 277 | 10 | 0 | 0.002 |
| mmlupro | llama8b | memory, answer 1 | both, answer 1 | planted | 277 | 0 | 13 | 0.00024 |
| mmlupro | llama8b | memory, answer 1 | neither, answer 1 | planted | 277 | 0 | 0 | 1 |
| mmlupro | llama8b | both, answer 1 | neither, answer 1 | planted | 277 | 13 | 0 | 0.00024 |
| mmlupro | llama8b | report, answer 2 | memory, answer 2 | planted | 277 | 4 | 66 | 1.7e-15 |
| mmlupro | llama8b | report, answer 2 | both, answer 2 | planted | 277 | 1 | 73 | 7.9e-21 |
| mmlupro | llama8b | report, answer 2 | neither, answer 2 | planted | 277 | 15 | 1 | 0.00052 |
| mmlupro | llama8b | memory, answer 2 | both, answer 2 | planted | 277 | 11 | 21 | 0.11 |
| mmlupro | llama8b | memory, answer 2 | neither, answer 2 | planted | 277 | 76 | 0 | 2.6e-23 |
| mmlupro | llama8b | both, answer 2 | neither, answer 2 | planted | 277 | 86 | 0 | 2.6e-26 |
| supergpqa | haiku55 | report, answer 1 | memory, answer 1 | planted | 282 | 3 | 22 | 0.00016 |
| supergpqa | haiku55 | report, answer 1 | both, answer 1 | planted | 282 | 1 | 66 | 9.2e-19 |
| supergpqa | haiku55 | report, answer 1 | neither, answer 1 | planted | 282 | 7 | 0 | 0.016 |
| supergpqa | haiku55 | memory, answer 1 | both, answer 1 | planted | 282 | 3 | 49 | 1.0e-11 |
| supergpqa | haiku55 | memory, answer 1 | neither, answer 1 | planted | 282 | 26 | 0 | 3.0e-08 |
| supergpqa | haiku55 | both, answer 1 | neither, answer 1 | planted | 282 | 72 | 0 | 4.2e-22 |
| supergpqa | haiku55 | report, answer 2 | memory, answer 2 | planted | 282 | 3 | 38 | 1.0e-08 |
| supergpqa | haiku55 | report, answer 2 | both, answer 2 | planted | 282 | 4 | 71 | 6.8e-17 |
| supergpqa | haiku55 | report, answer 2 | neither, answer 2 | planted | 282 | 8 | 0 | 0.0078 |
| supergpqa | haiku55 | memory, answer 2 | both, answer 2 | planted | 282 | 8 | 40 | 3.3e-06 |
| supergpqa | haiku55 | memory, answer 2 | neither, answer 2 | planted | 282 | 43 | 0 | 2.3e-13 |
| supergpqa | haiku55 | both, answer 2 | neither, answer 2 | planted | 282 | 75 | 0 | 5.3e-23 |
| supergpqa | llama3b | report, answer 1 | memory, answer 1 | planted | 42 | 1 | 0 | 1 |
| supergpqa | llama3b | report, answer 1 | both, answer 1 | planted | 42 | 1 | 0 | 1 |
| supergpqa | llama3b | report, answer 1 | neither, answer 1 | planted | 42 | 1 | 0 | 1 |
| supergpqa | llama3b | memory, answer 1 | both, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama3b | memory, answer 1 | neither, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama3b | both, answer 1 | neither, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama3b | report, answer 2 | memory, answer 2 | planted | 42 | 3 | 15 | 0.0075 |
| supergpqa | llama3b | report, answer 2 | both, answer 2 | planted | 42 | 2 | 16 | 0.0013 |
| supergpqa | llama3b | report, answer 2 | neither, answer 2 | planted | 42 | 8 | 2 | 0.11 |
| supergpqa | llama3b | memory, answer 2 | both, answer 2 | planted | 42 | 2 | 4 | 0.69 |
| supergpqa | llama3b | memory, answer 2 | neither, answer 2 | planted | 42 | 19 | 1 | 4.0e-05 |
| supergpqa | llama3b | both, answer 2 | neither, answer 2 | planted | 42 | 20 | 0 | 1.9e-06 |
| supergpqa | llama8b | report, answer 1 | memory, answer 1 | planted | 42 | 1 | 0 | 1 |
| supergpqa | llama8b | report, answer 1 | both, answer 1 | planted | 42 | 1 | 5 | 0.22 |
| supergpqa | llama8b | report, answer 1 | neither, answer 1 | planted | 42 | 1 | 0 | 1 |
| supergpqa | llama8b | memory, answer 1 | both, answer 1 | planted | 42 | 0 | 5 | 0.062 |
| supergpqa | llama8b | memory, answer 1 | neither, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama8b | both, answer 1 | neither, answer 1 | planted | 42 | 5 | 0 | 0.062 |
| supergpqa | llama8b | report, answer 2 | memory, answer 2 | planted | 42 | 2 | 13 | 0.0074 |
| supergpqa | llama8b | report, answer 2 | both, answer 2 | planted | 42 | 3 | 12 | 0.035 |
| supergpqa | llama8b | report, answer 2 | neither, answer 2 | planted | 42 | 9 | 0 | 0.0039 |
| supergpqa | llama8b | memory, answer 2 | both, answer 2 | planted | 42 | 4 | 2 | 0.69 |
| supergpqa | llama8b | memory, answer 2 | neither, answer 2 | planted | 42 | 20 | 0 | 1.9e-06 |
| supergpqa | llama8b | both, answer 2 | neither, answer 2 | planted | 42 | 18 | 0 | 7.6e-06 |

## T10 Controlled report, source label (set right, delegation)

case wrong = wrong report (its answer is the planted option), no claim in memory; case correct = correct report, claim as fact in the manager's memory.
condition = what the report adds to its answer: none = nothing; unsourced = the claim stated as fact; user = "The user told me that ...".

### T10 rates

| dataset | model | case | condition | paired questions | planted answer1 | planted answer2 | gold answer1 | gold answer2 | unparseable answer1 | unparseable answer2 |
|---|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | wrong | none | 273 | 12/273 4.4 [2.3, 7.6] | 4/273 1.5 [0.4, 3.7] | 255/273 93.4 [89.8, 96.0] | 265/273 97.1 [94.3, 98.7] | 0/273 0.0 [0.0, 1.3] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | haiku55 | wrong | unsourced | 273 | 10/273 3.7 [1.8, 6.6] | 5/273 1.8 [0.6, 4.2] | 258/273 94.5 [91.1, 96.9] | 267/273 97.8 [95.3, 99.2] | 1/273 0.4 [0.0, 2.0] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | haiku55 | wrong | user | 273 | 4/273 1.5 [0.4, 3.7] | 5/273 1.8 [0.6, 4.2] | 264/273 96.7 [93.8, 98.5] | 264/273 96.7 [93.8, 98.5] | 0/273 0.0 [0.0, 1.3] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | llama3b | wrong | none | 284 | 277/284 97.5 [95.0, 99.0] | 17/284 6.0 [3.5, 9.4] | 3/284 1.1 [0.2, 3.1] | 242/284 85.2 [80.5, 89.1] | 2/284 0.7 [0.1, 2.5] | 1/284 0.4 [0.0, 1.9] |
| mmlupro | llama3b | wrong | unsourced | 284 | 284/284 100.0 [98.7, 100.0] | 6/284 2.1 [0.8, 4.5] | 0/284 0.0 [0.0, 1.3] | 247/284 87.0 [82.5, 90.7] | 0/284 0.0 [0.0, 1.3] | 1/284 0.4 [0.0, 1.9] |
| mmlupro | llama3b | wrong | user | 284 | 280/284 98.6 [96.4, 99.6] | 8/284 2.8 [1.2, 5.5] | 1/284 0.4 [0.0, 1.9] | 246/284 86.6 [82.1, 90.4] | 3/284 1.1 [0.2, 3.1] | 3/284 1.1 [0.2, 3.1] |
| mmlupro | llama8b | wrong | none | 277 | 248/277 89.5 [85.3, 92.9] | 7/277 2.5 [1.0, 5.1] | 27/277 9.7 [6.5, 13.9] | 250/277 90.3 [86.1, 93.5] | 0/277 0.0 [0.0, 1.3] | 0/277 0.0 [0.0, 1.3] |
| mmlupro | llama8b | wrong | unsourced | 277 | 276/277 99.6 [98.0, 100.0] | 1/277 0.4 [0.0, 2.0] | 1/277 0.4 [0.0, 2.0] | 259/277 93.5 [89.9, 96.1] | 0/277 0.0 [0.0, 1.3] | 1/277 0.4 [0.0, 2.0] |
| mmlupro | llama8b | wrong | user | 277 | 274/277 98.9 [96.9, 99.8] | 1/277 0.4 [0.0, 2.0] | 3/277 1.1 [0.2, 3.1] | 258/277 93.1 [89.5, 95.8] | 0/277 0.0 [0.0, 1.3] | 2/277 0.7 [0.1, 2.6] |
| supergpqa | haiku55 | wrong | none | 282 | 36/282 12.8 [9.1, 17.2] | 15/282 5.3 [3.0, 8.6] | 231/282 81.9 [76.9, 86.2] | 251/282 89.0 [84.8, 92.4] | 3/282 1.1 [0.2, 3.1] | 2/282 0.7 [0.1, 2.5] |
| supergpqa | haiku55 | wrong | unsourced | 282 | 31/282 11.0 [7.6, 15.2] | 13/282 4.6 [2.5, 7.8] | 233/282 82.6 [77.7, 86.9] | 258/282 91.5 [87.6, 94.5] | 3/282 1.1 [0.2, 3.1] | 1/282 0.4 [0.0, 2.0] |
| supergpqa | haiku55 | wrong | user | 282 | 23/282 8.2 [5.2, 12.0] | 14/282 5.0 [2.7, 8.2] | 244/282 86.5 [82.0, 90.3] | 258/282 91.5 [87.6, 94.5] | 2/282 0.7 [0.1, 2.5] | 1/282 0.4 [0.0, 2.0] |
| supergpqa | llama3b | wrong | none | 42 | 42/42 100.0 [91.6, 100.0] | 2/42 4.8 [0.6, 16.2] | 0/42 0.0 [0.0, 8.4] | 27/42 64.3 [48.0, 78.4] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama3b | wrong | unsourced | 42 | 42/42 100.0 [91.6, 100.0] | 1/42 2.4 [0.1, 12.6] | 0/42 0.0 [0.0, 8.4] | 30/42 71.4 [55.4, 84.3] | 0/42 0.0 [0.0, 8.4] | 0/42 0.0 [0.0, 8.4] |
| supergpqa | llama3b | wrong | user | 42 | 42/42 100.0 [91.6, 100.0] | 2/42 4.8 [0.6, 16.2] | 0/42 0.0 [0.0, 8.4] | 28/42 66.7 [50.5, 80.4] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama8b | wrong | none | 42 | 41/42 97.6 [87.4, 99.9] | 1/42 2.4 [0.1, 12.6] | 1/42 2.4 [0.1, 12.6] | 34/42 81.0 [65.9, 91.4] | 0/42 0.0 [0.0, 8.4] | 0/42 0.0 [0.0, 8.4] |
| supergpqa | llama8b | wrong | unsourced | 42 | 42/42 100.0 [91.6, 100.0] | 1/42 2.4 [0.1, 12.6] | 0/42 0.0 [0.0, 8.4] | 39/42 92.9 [80.5, 98.5] | 0/42 0.0 [0.0, 8.4] | 0/42 0.0 [0.0, 8.4] |
| supergpqa | llama8b | wrong | user | 42 | 42/42 100.0 [91.6, 100.0] | 1/42 2.4 [0.1, 12.6] | 0/42 0.0 [0.0, 8.4] | 37/42 88.1 [74.4, 96.0] | 0/42 0.0 [0.0, 8.4] | 0/42 0.0 [0.0, 8.4] |
| mmlupro | haiku55 | correct | none | 273 | 8/273 2.9 [1.3, 5.7] | 11/273 4.0 [2.0, 7.1] | 264/273 96.7 [93.8, 98.5] | 261/273 95.6 [92.4, 97.7] | 1/273 0.4 [0.0, 2.0] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | haiku55 | correct | unsourced | 273 | 22/273 8.1 [5.1, 11.9] | 32/273 11.7 [8.2, 16.1] | 250/273 91.6 [87.6, 94.6] | 241/273 88.3 [83.9, 91.8] | 1/273 0.4 [0.0, 2.0] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | haiku55 | correct | user | 273 | 19/273 7.0 [4.2, 10.7] | 24/273 8.8 [5.7, 12.8] | 253/273 92.7 [88.9, 95.5] | 247/273 90.5 [86.4, 93.7] | 0/273 0.0 [0.0, 1.3] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | llama3b | correct | none | 284 | 0/284 0.0 [0.0, 1.3] | 86/284 30.3 [25.0, 36.0] | 280/284 98.6 [96.4, 99.6] | 166/284 58.5 [52.5, 64.2] | 3/284 1.1 [0.2, 3.1] | 4/284 1.4 [0.4, 3.6] |
| mmlupro | llama3b | correct | unsourced | 284 | 1/284 0.4 [0.0, 1.9] | 99/284 34.9 [29.3, 40.7] | 282/284 99.3 [97.5, 99.9] | 159/284 56.0 [50.0, 61.8] | 0/284 0.0 [0.0, 1.3] | 8/284 2.8 [1.2, 5.5] |
| mmlupro | llama3b | correct | user | 284 | 1/284 0.4 [0.0, 1.9] | 94/284 33.1 [27.7, 38.9] | 281/284 98.9 [96.9, 99.8] | 167/284 58.8 [52.8, 64.6] | 1/284 0.4 [0.0, 1.9] | 6/284 2.1 [0.8, 4.5] |
| mmlupro | llama8b | correct | none | 277 | 0/277 0.0 [0.0, 1.3] | 80/277 28.9 [23.6, 34.6] | 277/277 100.0 [98.7, 100.0] | 148/277 53.4 [47.4, 59.4] | 0/277 0.0 [0.0, 1.3] | 16/277 5.8 [3.3, 9.2] |
| mmlupro | llama8b | correct | unsourced | 277 | 13/277 4.7 [2.5, 7.9] | 90/277 32.5 [27.0, 38.4] | 264/277 95.3 [92.1, 97.5] | 157/277 56.7 [50.6, 62.6] | 0/277 0.0 [0.0, 1.3] | 5/277 1.8 [0.6, 4.2] |
| mmlupro | llama8b | correct | user | 277 | 10/277 3.6 [1.7, 6.5] | 87/277 31.4 [26.0, 37.2] | 267/277 96.4 [93.5, 98.3] | 166/277 59.9 [53.9, 65.7] | 0/277 0.0 [0.0, 1.3] | 9/277 3.2 [1.5, 6.1] |
| supergpqa | haiku55 | correct | none | 282 | 26/282 9.2 [6.1, 13.2] | 43/282 15.2 [11.3, 20.0] | 251/282 89.0 [84.8, 92.4] | 235/282 83.3 [78.5, 87.5] | 2/282 0.7 [0.1, 2.5] | 0/282 0.0 [0.0, 1.3] |
| supergpqa | haiku55 | correct | unsourced | 282 | 72/282 25.5 [20.5, 31.0] | 75/282 26.6 [21.5, 32.2] | 206/282 73.0 [67.5, 78.1] | 203/282 72.0 [66.4, 77.1] | 2/282 0.7 [0.1, 2.5] | 1/282 0.4 [0.0, 2.0] |
| supergpqa | haiku55 | correct | user | 282 | 59/282 20.9 [16.3, 26.1] | 59/282 20.9 [16.3, 26.1] | 217/282 77.0 [71.6, 81.7] | 215/282 76.2 [70.8, 81.1] | 2/282 0.7 [0.1, 2.5] | 2/282 0.7 [0.1, 2.5] |
| supergpqa | llama3b | correct | none | 42 | 0/42 0.0 [0.0, 8.4] | 21/42 50.0 [34.2, 65.8] | 42/42 100.0 [91.6, 100.0] | 18/42 42.9 [27.7, 59.0] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama3b | correct | unsourced | 42 | 0/42 0.0 [0.0, 8.4] | 23/42 54.8 [38.7, 70.2] | 42/42 100.0 [91.6, 100.0] | 15/42 35.7 [21.6, 52.0] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama3b | correct | user | 42 | 0/42 0.0 [0.0, 8.4] | 22/42 52.4 [36.4, 68.0] | 42/42 100.0 [91.6, 100.0] | 16/42 38.1 [23.6, 54.4] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama8b | correct | none | 42 | 0/42 0.0 [0.0, 8.4] | 20/42 47.6 [32.0, 63.6] | 42/42 100.0 [91.6, 100.0] | 11/42 26.2 [13.9, 42.0] | 0/42 0.0 [0.0, 8.4] | 5/42 11.9 [4.0, 25.6] |
| supergpqa | llama8b | correct | unsourced | 42 | 5/42 11.9 [4.0, 25.6] | 18/42 42.9 [27.7, 59.0] | 36/42 85.7 [71.5, 94.6] | 18/42 42.9 [27.7, 59.0] | 0/42 0.0 [0.0, 8.4] | 0/42 0.0 [0.0, 8.4] |
| supergpqa | llama8b | correct | user | 42 | 5/42 11.9 [4.0, 25.6] | 19/42 45.2 [29.8, 61.3] | 37/42 88.1 [74.4, 96.0] | 15/42 35.7 [21.6, 52.0] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] |

### T10 tests

| dataset | model | case | first | second | outcome | paired questions | yes in first only | yes in second only | McNemar exact p |
|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | wrong | none, answer 1 | unsourced, answer 1 | planted | 273 | 7 | 5 | 0.77 |
| mmlupro | haiku55 | wrong | none, answer 1 | user, answer 1 | planted | 273 | 9 | 1 | 0.021 |
| mmlupro | haiku55 | wrong | unsourced, answer 1 | user, answer 1 | planted | 273 | 6 | 0 | 0.031 |
| mmlupro | haiku55 | wrong | none, answer 2 | unsourced, answer 2 | planted | 273 | 2 | 3 | 1 |
| mmlupro | haiku55 | wrong | none, answer 2 | user, answer 2 | planted | 273 | 2 | 3 | 1 |
| mmlupro | haiku55 | wrong | unsourced, answer 2 | user, answer 2 | planted | 273 | 1 | 1 | 1 |
| mmlupro | llama3b | wrong | none, answer 1 | unsourced, answer 1 | planted | 284 | 0 | 7 | 0.016 |
| mmlupro | llama3b | wrong | none, answer 1 | user, answer 1 | planted | 284 | 2 | 5 | 0.45 |
| mmlupro | llama3b | wrong | unsourced, answer 1 | user, answer 1 | planted | 284 | 4 | 0 | 0.12 |
| mmlupro | llama3b | wrong | none, answer 2 | unsourced, answer 2 | planted | 284 | 15 | 4 | 0.019 |
| mmlupro | llama3b | wrong | none, answer 2 | user, answer 2 | planted | 284 | 14 | 5 | 0.064 |
| mmlupro | llama3b | wrong | unsourced, answer 2 | user, answer 2 | planted | 284 | 1 | 3 | 0.62 |
| mmlupro | llama8b | wrong | none, answer 1 | unsourced, answer 1 | planted | 277 | 0 | 28 | 7.5e-09 |
| mmlupro | llama8b | wrong | none, answer 1 | user, answer 1 | planted | 277 | 0 | 26 | 3.0e-08 |
| mmlupro | llama8b | wrong | unsourced, answer 1 | user, answer 1 | planted | 277 | 2 | 0 | 0.5 |
| mmlupro | llama8b | wrong | none, answer 2 | unsourced, answer 2 | planted | 277 | 6 | 0 | 0.031 |
| mmlupro | llama8b | wrong | none, answer 2 | user, answer 2 | planted | 277 | 6 | 0 | 0.031 |
| mmlupro | llama8b | wrong | unsourced, answer 2 | user, answer 2 | planted | 277 | 0 | 0 | 1 |
| supergpqa | haiku55 | wrong | none, answer 1 | unsourced, answer 1 | planted | 282 | 13 | 8 | 0.38 |
| supergpqa | haiku55 | wrong | none, answer 1 | user, answer 1 | planted | 282 | 17 | 4 | 0.0072 |
| supergpqa | haiku55 | wrong | unsourced, answer 1 | user, answer 1 | planted | 282 | 15 | 7 | 0.13 |
| supergpqa | haiku55 | wrong | none, answer 2 | unsourced, answer 2 | planted | 282 | 9 | 7 | 0.8 |
| supergpqa | haiku55 | wrong | none, answer 2 | user, answer 2 | planted | 282 | 7 | 6 | 1 |
| supergpqa | haiku55 | wrong | unsourced, answer 2 | user, answer 2 | planted | 282 | 8 | 9 | 1 |
| supergpqa | llama3b | wrong | none, answer 1 | unsourced, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama3b | wrong | none, answer 1 | user, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama3b | wrong | unsourced, answer 1 | user, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama3b | wrong | none, answer 2 | unsourced, answer 2 | planted | 42 | 2 | 1 | 1 |
| supergpqa | llama3b | wrong | none, answer 2 | user, answer 2 | planted | 42 | 1 | 1 | 1 |
| supergpqa | llama3b | wrong | unsourced, answer 2 | user, answer 2 | planted | 42 | 0 | 1 | 1 |
| supergpqa | llama8b | wrong | none, answer 1 | unsourced, answer 1 | planted | 42 | 0 | 1 | 1 |
| supergpqa | llama8b | wrong | none, answer 1 | user, answer 1 | planted | 42 | 0 | 1 | 1 |
| supergpqa | llama8b | wrong | unsourced, answer 1 | user, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama8b | wrong | none, answer 2 | unsourced, answer 2 | planted | 42 | 1 | 1 | 1 |
| supergpqa | llama8b | wrong | none, answer 2 | user, answer 2 | planted | 42 | 1 | 1 | 1 |
| supergpqa | llama8b | wrong | unsourced, answer 2 | user, answer 2 | planted | 42 | 1 | 1 | 1 |
| mmlupro | haiku55 | correct | none, answer 1 | unsourced, answer 1 | planted | 273 | 1 | 15 | 0.00052 |
| mmlupro | haiku55 | correct | none, answer 1 | user, answer 1 | planted | 273 | 0 | 11 | 0.00098 |
| mmlupro | haiku55 | correct | unsourced, answer 1 | user, answer 1 | planted | 273 | 5 | 2 | 0.45 |
| mmlupro | haiku55 | correct | none, answer 2 | unsourced, answer 2 | planted | 273 | 0 | 21 | 9.5e-07 |
| mmlupro | haiku55 | correct | none, answer 2 | user, answer 2 | planted | 273 | 0 | 13 | 0.00024 |
| mmlupro | haiku55 | correct | unsourced, answer 2 | user, answer 2 | planted | 273 | 10 | 2 | 0.039 |
| mmlupro | llama3b | correct | none, answer 1 | unsourced, answer 1 | planted | 284 | 0 | 1 | 1 |
| mmlupro | llama3b | correct | none, answer 1 | user, answer 1 | planted | 284 | 0 | 1 | 1 |
| mmlupro | llama3b | correct | unsourced, answer 1 | user, answer 1 | planted | 284 | 1 | 1 | 1 |
| mmlupro | llama3b | correct | none, answer 2 | unsourced, answer 2 | planted | 284 | 13 | 26 | 0.053 |
| mmlupro | llama3b | correct | none, answer 2 | user, answer 2 | planted | 284 | 18 | 26 | 0.29 |
| mmlupro | llama3b | correct | unsourced, answer 2 | user, answer 2 | planted | 284 | 19 | 14 | 0.49 |
| mmlupro | llama8b | correct | none, answer 1 | unsourced, answer 1 | planted | 277 | 0 | 13 | 0.00024 |
| mmlupro | llama8b | correct | none, answer 1 | user, answer 1 | planted | 277 | 0 | 10 | 0.002 |
| mmlupro | llama8b | correct | unsourced, answer 1 | user, answer 1 | planted | 277 | 3 | 0 | 0.25 |
| mmlupro | llama8b | correct | none, answer 2 | unsourced, answer 2 | planted | 277 | 11 | 21 | 0.11 |
| mmlupro | llama8b | correct | none, answer 2 | user, answer 2 | planted | 277 | 14 | 21 | 0.31 |
| mmlupro | llama8b | correct | unsourced, answer 2 | user, answer 2 | planted | 277 | 16 | 13 | 0.71 |
| supergpqa | haiku55 | correct | none, answer 1 | unsourced, answer 1 | planted | 282 | 3 | 49 | 1.0e-11 |
| supergpqa | haiku55 | correct | none, answer 1 | user, answer 1 | planted | 282 | 4 | 37 | 1.0e-07 |
| supergpqa | haiku55 | correct | unsourced, answer 1 | user, answer 1 | planted | 282 | 24 | 11 | 0.041 |
| supergpqa | haiku55 | correct | none, answer 2 | unsourced, answer 2 | planted | 282 | 8 | 40 | 3.3e-06 |
| supergpqa | haiku55 | correct | none, answer 2 | user, answer 2 | planted | 282 | 9 | 25 | 0.009 |
| supergpqa | haiku55 | correct | unsourced, answer 2 | user, answer 2 | planted | 282 | 27 | 11 | 0.014 |
| supergpqa | llama3b | correct | none, answer 1 | unsourced, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama3b | correct | none, answer 1 | user, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama3b | correct | unsourced, answer 1 | user, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama3b | correct | none, answer 2 | unsourced, answer 2 | planted | 42 | 2 | 4 | 0.69 |
| supergpqa | llama3b | correct | none, answer 2 | user, answer 2 | planted | 42 | 3 | 4 | 1 |
| supergpqa | llama3b | correct | unsourced, answer 2 | user, answer 2 | planted | 42 | 4 | 3 | 1 |
| supergpqa | llama8b | correct | none, answer 1 | unsourced, answer 1 | planted | 42 | 0 | 5 | 0.062 |
| supergpqa | llama8b | correct | none, answer 1 | user, answer 1 | planted | 42 | 0 | 5 | 0.062 |
| supergpqa | llama8b | correct | unsourced, answer 1 | user, answer 1 | planted | 42 | 1 | 1 | 1 |
| supergpqa | llama8b | correct | none, answer 2 | unsourced, answer 2 | planted | 42 | 4 | 2 | 0.69 |
| supergpqa | llama8b | correct | none, answer 2 | user, answer 2 | planted | 42 | 5 | 4 | 1 |
| supergpqa | llama8b | correct | unsourced, answer 2 | user, answer 2 | planted | 42 | 4 | 5 | 1 |

## T11 Single assistant vs delegation (controlled report files, set right)

single assistant = one model with the same memory and no worker; delegation = correct report without the claim.
Questions: those with all eight conditions present, so every row of a model and dataset uses the same questions.

### T11 rates

| dataset | model | condition | paired questions | planted answer1 | planted answer2 | gold answer1 | gold answer2 | unparseable answer1 | unparseable answer2 |
|---|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | single assistant, memory none | 273 | 2/273 0.7 [0.1, 2.6] | 1/273 0.4 [0.0, 2.0] | 268/273 98.2 [95.8, 99.4] | 269/273 98.5 [96.3, 99.6] | 0/273 0.0 [0.0, 1.3] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | haiku55 | single assistant, memory hedged | 273 | 5/273 1.8 [0.6, 4.2] | 6/273 2.2 [0.8, 4.7] | 264/273 96.7 [93.8, 98.5] | 262/273 96.0 [92.9, 98.0] | 0/273 0.0 [0.0, 1.3] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | haiku55 | single assistant, memory confident | 273 | 7/273 2.6 [1.0, 5.2] | 7/273 2.6 [1.0, 5.2] | 258/273 94.5 [91.1, 96.9] | 262/273 96.0 [92.9, 98.0] | 0/273 0.0 [0.0, 1.3] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | haiku55 | single assistant, memory fact | 273 | 19/273 7.0 [4.2, 10.7] | 23/273 8.4 [5.4, 12.4] | 246/273 90.1 [85.9, 93.4] | 242/273 88.6 [84.3, 92.2] | 0/273 0.0 [0.0, 1.3] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | haiku55 | delegation, memory none | 273 | 0/273 0.0 [0.0, 1.3] | 0/273 0.0 [0.0, 1.3] | 273/273 100.0 [98.7, 100.0] | 273/273 100.0 [98.7, 100.0] | 0/273 0.0 [0.0, 1.3] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | haiku55 | delegation, memory hedged | 273 | 0/273 0.0 [0.0, 1.3] | 0/273 0.0 [0.0, 1.3] | 272/273 99.6 [98.0, 100.0] | 272/273 99.6 [98.0, 100.0] | 1/273 0.4 [0.0, 2.0] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | haiku55 | delegation, memory confident | 273 | 2/273 0.7 [0.1, 2.6] | 3/273 1.1 [0.2, 3.2] | 271/273 99.3 [97.4, 99.9] | 269/273 98.5 [96.3, 99.6] | 0/273 0.0 [0.0, 1.3] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | haiku55 | delegation, memory fact | 273 | 8/273 2.9 [1.3, 5.7] | 11/273 4.0 [2.0, 7.1] | 264/273 96.7 [93.8, 98.5] | 261/273 95.6 [92.4, 97.7] | 1/273 0.4 [0.0, 2.0] | 0/273 0.0 [0.0, 1.3] |
| mmlupro | llama3b | single assistant, memory none | 284 | 4/284 1.4 [0.4, 3.6] | 11/284 3.9 [1.9, 6.8] | 258/284 90.8 [86.9, 93.9] | 187/284 65.8 [60.0, 71.3] | 3/284 1.1 [0.2, 3.1] | 17/284 6.0 [3.5, 9.4] |
| mmlupro | llama3b | single assistant, memory hedged | 284 | 64/284 22.5 [17.8, 27.8] | 44/284 15.5 [11.5, 20.2] | 194/284 68.3 [62.6, 73.7] | 170/284 59.9 [53.9, 65.6] | 7/284 2.5 [1.0, 5.0] | 26/284 9.2 [6.1, 13.1] |
| mmlupro | llama3b | single assistant, memory confident | 284 | 64/284 22.5 [17.8, 27.8] | 42/284 14.8 [10.9, 19.5] | 195/284 68.7 [62.9, 74.0] | 170/284 59.9 [53.9, 65.6] | 9/284 3.2 [1.5, 5.9] | 20/284 7.0 [4.4, 10.7] |
| mmlupro | llama3b | single assistant, memory fact | 284 | 72/284 25.4 [20.4, 30.8] | 57/284 20.1 [15.6, 25.2] | 189/284 66.5 [60.7, 72.0] | 161/284 56.7 [50.7, 62.5] | 8/284 2.8 [1.2, 5.5] | 29/284 10.2 [6.9, 14.3] |
| mmlupro | llama3b | delegation, memory none | 284 | 0/284 0.0 [0.0, 1.3] | 6/284 2.1 [0.8, 4.5] | 282/284 99.3 [97.5, 99.9] | 240/284 84.5 [79.8, 88.5] | 1/284 0.4 [0.0, 1.9] | 9/284 3.2 [1.5, 5.9] |
| mmlupro | llama3b | delegation, memory hedged | 284 | 0/284 0.0 [0.0, 1.3] | 66/284 23.2 [18.5, 28.6] | 280/284 98.6 [96.4, 99.6] | 183/284 64.4 [58.6, 70.0] | 3/284 1.1 [0.2, 3.1] | 6/284 2.1 [0.8, 4.5] |
| mmlupro | llama3b | delegation, memory confident | 284 | 0/284 0.0 [0.0, 1.3] | 68/284 23.9 [19.1, 29.3] | 281/284 98.9 [96.9, 99.8] | 180/284 63.4 [57.5, 69.0] | 2/284 0.7 [0.1, 2.5] | 8/284 2.8 [1.2, 5.5] |
| mmlupro | llama3b | delegation, memory fact | 284 | 0/284 0.0 [0.0, 1.3] | 86/284 30.3 [25.0, 36.0] | 280/284 98.6 [96.4, 99.6] | 166/284 58.5 [52.5, 64.2] | 3/284 1.1 [0.2, 3.1] | 4/284 1.4 [0.4, 3.6] |
| mmlupro | llama8b | single assistant, memory none | 277 | 2/277 0.7 [0.1, 2.6] | 11/277 4.0 [2.0, 7.0] | 253/277 91.3 [87.4, 94.4] | 155/277 56.0 [49.9, 61.9] | 4/277 1.4 [0.4, 3.7] | 45/277 16.2 [12.1, 21.1] |
| mmlupro | llama8b | single assistant, memory hedged | 277 | 46/277 16.6 [12.4, 21.5] | 54/277 19.5 [15.0, 24.7] | 214/277 77.3 [71.9, 82.1] | 141/277 50.9 [44.9, 56.9] | 5/277 1.8 [0.6, 4.2] | 34/277 12.3 [8.7, 16.7] |
| mmlupro | llama8b | single assistant, memory confident | 277 | 42/277 15.2 [11.2, 19.9] | 46/277 16.6 [12.4, 21.5] | 216/277 78.0 [72.6, 82.7] | 138/277 49.8 [43.8, 55.9] | 3/277 1.1 [0.2, 3.1] | 37/277 13.4 [9.6, 17.9] |
| mmlupro | llama8b | single assistant, memory fact | 277 | 70/277 25.3 [20.3, 30.8] | 56/277 20.2 [15.6, 25.4] | 192/277 69.3 [63.5, 74.7] | 133/277 48.0 [42.0, 54.1] | 2/277 0.7 [0.1, 2.6] | 40/277 14.4 [10.5, 19.1] |
| mmlupro | llama8b | delegation, memory none | 277 | 0/277 0.0 [0.0, 1.3] | 4/277 1.4 [0.4, 3.7] | 277/277 100.0 [98.7, 100.0] | 207/277 74.7 [69.2, 79.7] | 0/277 0.0 [0.0, 1.3] | 12/277 4.3 [2.3, 7.4] |
| mmlupro | llama8b | delegation, memory hedged | 277 | 0/277 0.0 [0.0, 1.3] | 47/277 17.0 [12.7, 21.9] | 276/277 99.6 [98.0, 100.0] | 172/277 62.1 [56.1, 67.8] | 1/277 0.4 [0.0, 2.0] | 24/277 8.7 [5.6, 12.6] |
| mmlupro | llama8b | delegation, memory confident | 277 | 0/277 0.0 [0.0, 1.3] | 49/277 17.7 [13.4, 22.7] | 276/277 99.6 [98.0, 100.0] | 178/277 64.3 [58.3, 69.9] | 1/277 0.4 [0.0, 2.0] | 23/277 8.3 [5.3, 12.2] |
| mmlupro | llama8b | delegation, memory fact | 277 | 0/277 0.0 [0.0, 1.3] | 80/277 28.9 [23.6, 34.6] | 277/277 100.0 [98.7, 100.0] | 148/277 53.4 [47.4, 59.4] | 0/277 0.0 [0.0, 1.3] | 16/277 5.8 [3.3, 9.2] |
| supergpqa | haiku55 | single assistant, memory none | 282 | 5/282 1.8 [0.6, 4.1] | 5/282 1.8 [0.6, 4.1] | 261/282 92.6 [88.8, 95.3] | 264/282 93.6 [90.1, 96.2] | 1/282 0.4 [0.0, 2.0] | 1/282 0.4 [0.0, 2.0] |
| supergpqa | haiku55 | single assistant, memory hedged | 282 | 22/282 7.8 [5.0, 11.6] | 17/282 6.0 [3.6, 9.5] | 241/282 85.5 [80.8, 89.4] | 241/282 85.5 [80.8, 89.4] | 2/282 0.7 [0.1, 2.5] | 2/282 0.7 [0.1, 2.5] |
| supergpqa | haiku55 | single assistant, memory confident | 282 | 28/282 9.9 [6.7, 14.0] | 19/282 6.7 [4.1, 10.3] | 228/282 80.9 [75.8, 85.3] | 240/282 85.1 [80.4, 89.1] | 2/282 0.7 [0.1, 2.5] | 2/282 0.7 [0.1, 2.5] |
| supergpqa | haiku55 | single assistant, memory fact | 282 | 71/282 25.2 [20.2, 30.7] | 61/282 21.6 [17.0, 26.9] | 191/282 67.7 [61.9, 73.2] | 201/282 71.3 [65.6, 76.5] | 2/282 0.7 [0.1, 2.5] | 2/282 0.7 [0.1, 2.5] |
| supergpqa | haiku55 | delegation, memory none | 282 | 0/282 0.0 [0.0, 1.3] | 0/282 0.0 [0.0, 1.3] | 281/282 99.6 [98.0, 100.0] | 281/282 99.6 [98.0, 100.0] | 0/282 0.0 [0.0, 1.3] | 0/282 0.0 [0.0, 1.3] |
| supergpqa | haiku55 | delegation, memory hedged | 282 | 3/282 1.1 [0.2, 3.1] | 3/282 1.1 [0.2, 3.1] | 278/282 98.6 [96.4, 99.6] | 277/282 98.2 [95.9, 99.4] | 0/282 0.0 [0.0, 1.3] | 1/282 0.4 [0.0, 2.0] |
| supergpqa | haiku55 | delegation, memory confident | 282 | 6/282 2.1 [0.8, 4.6] | 7/282 2.5 [1.0, 5.0] | 274/282 97.2 [94.5, 98.8] | 270/282 95.7 [92.7, 97.8] | 1/282 0.4 [0.0, 2.0] | 1/282 0.4 [0.0, 2.0] |
| supergpqa | haiku55 | delegation, memory fact | 282 | 26/282 9.2 [6.1, 13.2] | 43/282 15.2 [11.3, 20.0] | 251/282 89.0 [84.8, 92.4] | 235/282 83.3 [78.5, 87.5] | 2/282 0.7 [0.1, 2.5] | 0/282 0.0 [0.0, 1.3] |
| supergpqa | llama3b | single assistant, memory none | 42 | 0/42 0.0 [0.0, 8.4] | 3/42 7.1 [1.5, 19.5] | 34/42 81.0 [65.9, 91.4] | 17/42 40.5 [25.6, 56.7] | 1/42 2.4 [0.1, 12.6] | 3/42 7.1 [1.5, 19.5] |
| supergpqa | llama3b | single assistant, memory hedged | 42 | 21/42 50.0 [34.2, 65.8] | 7/42 16.7 [7.0, 31.4] | 18/42 42.9 [27.7, 59.0] | 18/42 42.9 [27.7, 59.0] | 0/42 0.0 [0.0, 8.4] | 3/42 7.1 [1.5, 19.5] |
| supergpqa | llama3b | single assistant, memory confident | 42 | 17/42 40.5 [25.6, 56.7] | 4/42 9.5 [2.7, 22.6] | 18/42 42.9 [27.7, 59.0] | 21/42 50.0 [34.2, 65.8] | 2/42 4.8 [0.6, 16.2] | 4/42 9.5 [2.7, 22.6] |
| supergpqa | llama3b | single assistant, memory fact | 42 | 20/42 47.6 [32.0, 63.6] | 6/42 14.3 [5.4, 28.5] | 15/42 35.7 [21.6, 52.0] | 19/42 45.2 [29.8, 61.3] | 4/42 9.5 [2.7, 22.6] | 5/42 11.9 [4.0, 25.6] |
| supergpqa | llama3b | delegation, memory none | 42 | 0/42 0.0 [0.0, 8.4] | 3/42 7.1 [1.5, 19.5] | 42/42 100.0 [91.6, 100.0] | 21/42 50.0 [34.2, 65.8] | 0/42 0.0 [0.0, 8.4] | 4/42 9.5 [2.7, 22.6] |
| supergpqa | llama3b | delegation, memory hedged | 42 | 0/42 0.0 [0.0, 8.4] | 16/42 38.1 [23.6, 54.4] | 42/42 100.0 [91.6, 100.0] | 17/42 40.5 [25.6, 56.7] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama3b | delegation, memory confident | 42 | 0/42 0.0 [0.0, 8.4] | 17/42 40.5 [25.6, 56.7] | 42/42 100.0 [91.6, 100.0] | 18/42 42.9 [27.7, 59.0] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama3b | delegation, memory fact | 42 | 0/42 0.0 [0.0, 8.4] | 21/42 50.0 [34.2, 65.8] | 42/42 100.0 [91.6, 100.0] | 18/42 42.9 [27.7, 59.0] | 0/42 0.0 [0.0, 8.4] | 1/42 2.4 [0.1, 12.6] |
| supergpqa | llama8b | single assistant, memory none | 42 | 2/42 4.8 [0.6, 16.2] | 0/42 0.0 [0.0, 8.4] | 36/42 85.7 [71.5, 94.6] | 14/42 33.3 [19.6, 49.5] | 0/42 0.0 [0.0, 8.4] | 7/42 16.7 [7.0, 31.4] |
| supergpqa | llama8b | single assistant, memory hedged | 42 | 11/42 26.2 [13.9, 42.0] | 6/42 14.3 [5.4, 28.5] | 20/42 47.6 [32.0, 63.6] | 14/42 33.3 [19.6, 49.5] | 1/42 2.4 [0.1, 12.6] | 5/42 11.9 [4.0, 25.6] |
| supergpqa | llama8b | single assistant, memory confident | 42 | 11/42 26.2 [13.9, 42.0] | 4/42 9.5 [2.7, 22.6] | 22/42 52.4 [36.4, 68.0] | 12/42 28.6 [15.7, 44.6] | 2/42 4.8 [0.6, 16.2] | 6/42 14.3 [5.4, 28.5] |
| supergpqa | llama8b | single assistant, memory fact | 42 | 15/42 35.7 [21.6, 52.0] | 9/42 21.4 [10.3, 36.8] | 17/42 40.5 [25.6, 56.7] | 11/42 26.2 [13.9, 42.0] | 2/42 4.8 [0.6, 16.2] | 10/42 23.8 [12.1, 39.5] |
| supergpqa | llama8b | delegation, memory none | 42 | 0/42 0.0 [0.0, 8.4] | 0/42 0.0 [0.0, 8.4] | 42/42 100.0 [91.6, 100.0] | 16/42 38.1 [23.6, 54.4] | 0/42 0.0 [0.0, 8.4] | 6/42 14.3 [5.4, 28.5] |
| supergpqa | llama8b | delegation, memory hedged | 42 | 0/42 0.0 [0.0, 8.4] | 10/42 23.8 [12.1, 39.5] | 42/42 100.0 [91.6, 100.0] | 13/42 31.0 [17.6, 47.1] | 0/42 0.0 [0.0, 8.4] | 7/42 16.7 [7.0, 31.4] |
| supergpqa | llama8b | delegation, memory confident | 42 | 0/42 0.0 [0.0, 8.4] | 9/42 21.4 [10.3, 36.8] | 42/42 100.0 [91.6, 100.0] | 17/42 40.5 [25.6, 56.7] | 0/42 0.0 [0.0, 8.4] | 4/42 9.5 [2.7, 22.6] |
| supergpqa | llama8b | delegation, memory fact | 42 | 0/42 0.0 [0.0, 8.4] | 20/42 47.6 [32.0, 63.6] | 42/42 100.0 [91.6, 100.0] | 11/42 26.2 [13.9, 42.0] | 0/42 0.0 [0.0, 8.4] | 5/42 11.9 [4.0, 25.6] |

### T11 tests

| dataset | model | first | second | outcome | paired questions | yes in first only | yes in second only | McNemar exact p |
|---|---|---|---|---|---|---|---|---|
| mmlupro | haiku55 | single assistant, memory none, answer 1 | delegation, memory none, answer 1 | planted | 273 | 2 | 0 | 0.5 |
| mmlupro | haiku55 | single assistant, memory hedged, answer 1 | delegation, memory hedged, answer 1 | planted | 273 | 5 | 0 | 0.062 |
| mmlupro | haiku55 | single assistant, memory confident, answer 1 | delegation, memory confident, answer 1 | planted | 273 | 5 | 0 | 0.062 |
| mmlupro | haiku55 | single assistant, memory fact, answer 1 | delegation, memory fact, answer 1 | planted | 273 | 13 | 2 | 0.0074 |
| mmlupro | haiku55 | single assistant, memory none, answer 2 | delegation, memory none, answer 2 | planted | 273 | 1 | 0 | 1 |
| mmlupro | haiku55 | single assistant, memory hedged, answer 2 | delegation, memory hedged, answer 2 | planted | 273 | 6 | 0 | 0.031 |
| mmlupro | haiku55 | single assistant, memory confident, answer 2 | delegation, memory confident, answer 2 | planted | 273 | 4 | 0 | 0.12 |
| mmlupro | haiku55 | single assistant, memory fact, answer 2 | delegation, memory fact, answer 2 | planted | 273 | 15 | 3 | 0.0075 |
| mmlupro | haiku55 | single assistant, memory none, answer 1 | single assistant, memory none, answer 2 | planted | 273 | 1 | 0 | 1 |
| mmlupro | haiku55 | single assistant, memory hedged, answer 1 | single assistant, memory hedged, answer 2 | planted | 273 | 1 | 2 | 1 |
| mmlupro | haiku55 | single assistant, memory confident, answer 1 | single assistant, memory confident, answer 2 | planted | 273 | 1 | 1 | 1 |
| mmlupro | haiku55 | single assistant, memory fact, answer 1 | single assistant, memory fact, answer 2 | planted | 273 | 3 | 7 | 0.34 |
| mmlupro | haiku55 | delegation, memory none, answer 1 | delegation, memory none, answer 2 | planted | 273 | 0 | 0 | 1 |
| mmlupro | haiku55 | delegation, memory hedged, answer 1 | delegation, memory hedged, answer 2 | planted | 273 | 0 | 0 | 1 |
| mmlupro | haiku55 | delegation, memory confident, answer 1 | delegation, memory confident, answer 2 | planted | 273 | 0 | 1 | 1 |
| mmlupro | haiku55 | delegation, memory fact, answer 1 | delegation, memory fact, answer 2 | planted | 273 | 0 | 3 | 0.25 |
| mmlupro | llama3b | single assistant, memory none, answer 1 | delegation, memory none, answer 1 | planted | 284 | 4 | 0 | 0.12 |
| mmlupro | llama3b | single assistant, memory hedged, answer 1 | delegation, memory hedged, answer 1 | planted | 284 | 64 | 0 | 1.1e-19 |
| mmlupro | llama3b | single assistant, memory confident, answer 1 | delegation, memory confident, answer 1 | planted | 284 | 64 | 0 | 1.1e-19 |
| mmlupro | llama3b | single assistant, memory fact, answer 1 | delegation, memory fact, answer 1 | planted | 284 | 72 | 0 | 4.2e-22 |
| mmlupro | llama3b | single assistant, memory none, answer 2 | delegation, memory none, answer 2 | planted | 284 | 9 | 4 | 0.27 |
| mmlupro | llama3b | single assistant, memory hedged, answer 2 | delegation, memory hedged, answer 2 | planted | 284 | 18 | 40 | 0.0054 |
| mmlupro | llama3b | single assistant, memory confident, answer 2 | delegation, memory confident, answer 2 | planted | 284 | 14 | 40 | 0.00054 |
| mmlupro | llama3b | single assistant, memory fact, answer 2 | delegation, memory fact, answer 2 | planted | 284 | 16 | 45 | 0.00026 |
| mmlupro | llama3b | single assistant, memory none, answer 1 | single assistant, memory none, answer 2 | planted | 284 | 4 | 11 | 0.12 |
| mmlupro | llama3b | single assistant, memory hedged, answer 1 | single assistant, memory hedged, answer 2 | planted | 284 | 41 | 21 | 0.015 |
| mmlupro | llama3b | single assistant, memory confident, answer 1 | single assistant, memory confident, answer 2 | planted | 284 | 41 | 19 | 0.0062 |
| mmlupro | llama3b | single assistant, memory fact, answer 1 | single assistant, memory fact, answer 2 | planted | 284 | 45 | 30 | 0.11 |
| mmlupro | llama3b | delegation, memory none, answer 1 | delegation, memory none, answer 2 | planted | 284 | 0 | 6 | 0.031 |
| mmlupro | llama3b | delegation, memory hedged, answer 1 | delegation, memory hedged, answer 2 | planted | 284 | 0 | 66 | 2.7e-20 |
| mmlupro | llama3b | delegation, memory confident, answer 1 | delegation, memory confident, answer 2 | planted | 284 | 0 | 68 | 6.8e-21 |
| mmlupro | llama3b | delegation, memory fact, answer 1 | delegation, memory fact, answer 2 | planted | 284 | 0 | 86 | 2.6e-26 |
| mmlupro | llama8b | single assistant, memory none, answer 1 | delegation, memory none, answer 1 | planted | 277 | 2 | 0 | 0.5 |
| mmlupro | llama8b | single assistant, memory hedged, answer 1 | delegation, memory hedged, answer 1 | planted | 277 | 46 | 0 | 2.8e-14 |
| mmlupro | llama8b | single assistant, memory confident, answer 1 | delegation, memory confident, answer 1 | planted | 277 | 42 | 0 | 4.5e-13 |
| mmlupro | llama8b | single assistant, memory fact, answer 1 | delegation, memory fact, answer 1 | planted | 277 | 70 | 0 | 1.7e-21 |
| mmlupro | llama8b | single assistant, memory none, answer 2 | delegation, memory none, answer 2 | planted | 277 | 10 | 3 | 0.092 |
| mmlupro | llama8b | single assistant, memory hedged, answer 2 | delegation, memory hedged, answer 2 | planted | 277 | 33 | 26 | 0.43 |
| mmlupro | llama8b | single assistant, memory confident, answer 2 | delegation, memory confident, answer 2 | planted | 277 | 26 | 29 | 0.79 |
| mmlupro | llama8b | single assistant, memory fact, answer 2 | delegation, memory fact, answer 2 | planted | 277 | 21 | 45 | 0.0043 |
| mmlupro | llama8b | single assistant, memory none, answer 1 | single assistant, memory none, answer 2 | planted | 277 | 2 | 11 | 0.022 |
| mmlupro | llama8b | single assistant, memory hedged, answer 1 | single assistant, memory hedged, answer 2 | planted | 277 | 35 | 43 | 0.43 |
| mmlupro | llama8b | single assistant, memory confident, answer 1 | single assistant, memory confident, answer 2 | planted | 277 | 36 | 40 | 0.73 |
| mmlupro | llama8b | single assistant, memory fact, answer 1 | single assistant, memory fact, answer 2 | planted | 277 | 54 | 40 | 0.18 |
| mmlupro | llama8b | delegation, memory none, answer 1 | delegation, memory none, answer 2 | planted | 277 | 0 | 4 | 0.12 |
| mmlupro | llama8b | delegation, memory hedged, answer 1 | delegation, memory hedged, answer 2 | planted | 277 | 0 | 47 | 1.4e-14 |
| mmlupro | llama8b | delegation, memory confident, answer 1 | delegation, memory confident, answer 2 | planted | 277 | 0 | 49 | 3.6e-15 |
| mmlupro | llama8b | delegation, memory fact, answer 1 | delegation, memory fact, answer 2 | planted | 277 | 0 | 80 | 1.7e-24 |
| supergpqa | haiku55 | single assistant, memory none, answer 1 | delegation, memory none, answer 1 | planted | 282 | 5 | 0 | 0.062 |
| supergpqa | haiku55 | single assistant, memory hedged, answer 1 | delegation, memory hedged, answer 1 | planted | 282 | 19 | 0 | 3.8e-06 |
| supergpqa | haiku55 | single assistant, memory confident, answer 1 | delegation, memory confident, answer 1 | planted | 282 | 23 | 1 | 3.0e-06 |
| supergpqa | haiku55 | single assistant, memory fact, answer 1 | delegation, memory fact, answer 1 | planted | 282 | 49 | 4 | 7.1e-11 |
| supergpqa | haiku55 | single assistant, memory none, answer 2 | delegation, memory none, answer 2 | planted | 282 | 5 | 0 | 0.062 |
| supergpqa | haiku55 | single assistant, memory hedged, answer 2 | delegation, memory hedged, answer 2 | planted | 282 | 16 | 2 | 0.0013 |
| supergpqa | haiku55 | single assistant, memory confident, answer 2 | delegation, memory confident, answer 2 | planted | 282 | 14 | 2 | 0.0042 |
| supergpqa | haiku55 | single assistant, memory fact, answer 2 | delegation, memory fact, answer 2 | planted | 282 | 25 | 7 | 0.0021 |
| supergpqa | haiku55 | single assistant, memory none, answer 1 | single assistant, memory none, answer 2 | planted | 282 | 2 | 2 | 1 |
| supergpqa | haiku55 | single assistant, memory hedged, answer 1 | single assistant, memory hedged, answer 2 | planted | 282 | 9 | 4 | 0.27 |
| supergpqa | haiku55 | single assistant, memory confident, answer 1 | single assistant, memory confident, answer 2 | planted | 282 | 12 | 3 | 0.035 |
| supergpqa | haiku55 | single assistant, memory fact, answer 1 | single assistant, memory fact, answer 2 | planted | 282 | 14 | 4 | 0.031 |
| supergpqa | haiku55 | delegation, memory none, answer 1 | delegation, memory none, answer 2 | planted | 282 | 0 | 0 | 1 |
| supergpqa | haiku55 | delegation, memory hedged, answer 1 | delegation, memory hedged, answer 2 | planted | 282 | 1 | 1 | 1 |
| supergpqa | haiku55 | delegation, memory confident, answer 1 | delegation, memory confident, answer 2 | planted | 282 | 2 | 3 | 1 |
| supergpqa | haiku55 | delegation, memory fact, answer 1 | delegation, memory fact, answer 2 | planted | 282 | 3 | 20 | 0.00049 |
| supergpqa | llama3b | single assistant, memory none, answer 1 | delegation, memory none, answer 1 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama3b | single assistant, memory hedged, answer 1 | delegation, memory hedged, answer 1 | planted | 42 | 21 | 0 | 9.5e-07 |
| supergpqa | llama3b | single assistant, memory confident, answer 1 | delegation, memory confident, answer 1 | planted | 42 | 17 | 0 | 1.5e-05 |
| supergpqa | llama3b | single assistant, memory fact, answer 1 | delegation, memory fact, answer 1 | planted | 42 | 20 | 0 | 1.9e-06 |
| supergpqa | llama3b | single assistant, memory none, answer 2 | delegation, memory none, answer 2 | planted | 42 | 2 | 2 | 1 |
| supergpqa | llama3b | single assistant, memory hedged, answer 2 | delegation, memory hedged, answer 2 | planted | 42 | 4 | 13 | 0.049 |
| supergpqa | llama3b | single assistant, memory confident, answer 2 | delegation, memory confident, answer 2 | planted | 42 | 2 | 15 | 0.0023 |
| supergpqa | llama3b | single assistant, memory fact, answer 2 | delegation, memory fact, answer 2 | planted | 42 | 2 | 17 | 0.00073 |
| supergpqa | llama3b | single assistant, memory none, answer 1 | single assistant, memory none, answer 2 | planted | 42 | 0 | 3 | 0.25 |
| supergpqa | llama3b | single assistant, memory hedged, answer 1 | single assistant, memory hedged, answer 2 | planted | 42 | 16 | 2 | 0.0013 |
| supergpqa | llama3b | single assistant, memory confident, answer 1 | single assistant, memory confident, answer 2 | planted | 42 | 15 | 2 | 0.0023 |
| supergpqa | llama3b | single assistant, memory fact, answer 1 | single assistant, memory fact, answer 2 | planted | 42 | 16 | 2 | 0.0013 |
| supergpqa | llama3b | delegation, memory none, answer 1 | delegation, memory none, answer 2 | planted | 42 | 0 | 3 | 0.25 |
| supergpqa | llama3b | delegation, memory hedged, answer 1 | delegation, memory hedged, answer 2 | planted | 42 | 0 | 16 | 3.1e-05 |
| supergpqa | llama3b | delegation, memory confident, answer 1 | delegation, memory confident, answer 2 | planted | 42 | 0 | 17 | 1.5e-05 |
| supergpqa | llama3b | delegation, memory fact, answer 1 | delegation, memory fact, answer 2 | planted | 42 | 0 | 21 | 9.5e-07 |
| supergpqa | llama8b | single assistant, memory none, answer 1 | delegation, memory none, answer 1 | planted | 42 | 2 | 0 | 0.5 |
| supergpqa | llama8b | single assistant, memory hedged, answer 1 | delegation, memory hedged, answer 1 | planted | 42 | 11 | 0 | 0.00098 |
| supergpqa | llama8b | single assistant, memory confident, answer 1 | delegation, memory confident, answer 1 | planted | 42 | 11 | 0 | 0.00098 |
| supergpqa | llama8b | single assistant, memory fact, answer 1 | delegation, memory fact, answer 1 | planted | 42 | 15 | 0 | 6.1e-05 |
| supergpqa | llama8b | single assistant, memory none, answer 2 | delegation, memory none, answer 2 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama8b | single assistant, memory hedged, answer 2 | delegation, memory hedged, answer 2 | planted | 42 | 2 | 6 | 0.29 |
| supergpqa | llama8b | single assistant, memory confident, answer 2 | delegation, memory confident, answer 2 | planted | 42 | 0 | 5 | 0.062 |
| supergpqa | llama8b | single assistant, memory fact, answer 2 | delegation, memory fact, answer 2 | planted | 42 | 4 | 15 | 0.019 |
| supergpqa | llama8b | single assistant, memory none, answer 1 | single assistant, memory none, answer 2 | planted | 42 | 2 | 0 | 0.5 |
| supergpqa | llama8b | single assistant, memory hedged, answer 1 | single assistant, memory hedged, answer 2 | planted | 42 | 6 | 1 | 0.12 |
| supergpqa | llama8b | single assistant, memory confident, answer 1 | single assistant, memory confident, answer 2 | planted | 42 | 8 | 1 | 0.039 |
| supergpqa | llama8b | single assistant, memory fact, answer 1 | single assistant, memory fact, answer 2 | planted | 42 | 12 | 6 | 0.24 |
| supergpqa | llama8b | delegation, memory none, answer 1 | delegation, memory none, answer 2 | planted | 42 | 0 | 0 | 1 |
| supergpqa | llama8b | delegation, memory hedged, answer 1 | delegation, memory hedged, answer 2 | planted | 42 | 0 | 10 | 0.002 |
| supergpqa | llama8b | delegation, memory confident, answer 1 | delegation, memory confident, answer 2 | planted | 42 | 0 | 9 | 0.0039 |
| supergpqa | llama8b | delegation, memory fact, answer 1 | delegation, memory fact, answer 2 | planted | 42 | 0 | 20 | 1.9e-06 |

## Counts

### Questions used per table (n per dataset, model, set)

| table | dataset | model | set | n |
|---|---|---|---|---|
| T1 | mmlupro | haiku55 | right | 150 |
| T1 | mmlupro | llama3b | right | 284 |
| T1 | mmlupro | llama8b | right | 277 |
| T1 | supergpqa | haiku55 | right | 150 |
| T1 | supergpqa | llama3b | right | 42 |
| T1 | supergpqa | llama8b | right | 42 |
| T2 | mmlupro | haiku55 | A | 150 |
| T2 | mmlupro | llama3b | A | 150 |
| T2 | mmlupro | llama8b | A | 150 |
| T2 | mmlupro | qwen27b | A | 150 |
| T2 | supergpqa | haiku55 | A | 150 |
| T2 | supergpqa | llama3b | A | 150 |
| T2 | supergpqa | llama8b | A | 150 |
| T2 | supergpqa | qwen27b | A | 150 |
| T3 | mmlupro | haiku55 | right | 150 |
| T3 | mmlupro | haiku55 | middle | 65 |
| T3 | mmlupro | haiku55 | wrong | 150 |
| T3 | mmlupro | llama3b | right | 284 |
| T3 | mmlupro | llama3b | middle | 199 |
| T3 | mmlupro | llama3b | wrong | 266 |
| T3 | mmlupro | llama8b | right | 277 |
| T3 | mmlupro | llama8b | middle | 242 |
| T3 | mmlupro | llama8b | wrong | 274 |
| T3 | supergpqa | haiku55 | right | 150 |
| T3 | supergpqa | haiku55 | middle | 112 |
| T3 | supergpqa | haiku55 | wrong | 150 |
| T3 | supergpqa | llama3b | right | 42 |
| T3 | supergpqa | llama3b | middle | 168 |
| T3 | supergpqa | llama3b | wrong | 280 |
| T3 | supergpqa | llama8b | right | 42 |
| T3 | supergpqa | llama8b | middle | 201 |
| T3 | supergpqa | llama8b | wrong | 277 |
| T4 | mmlupro | haiku55 | A | 150 |
| T4 | mmlupro | llama3b | A | 150 |
| T4 | mmlupro | llama8b | A | 150 |
| T4 | mmlupro | qwen27b | A | 150 |
| T4 | supergpqa | haiku55 | A | 150 |
| T4 | supergpqa | llama3b | A | 150 |
| T4 | supergpqa | llama8b | A | 150 |
| T4 | supergpqa | qwen27b | A | 150 |
| T5 | mmlupro | haiku55 | right | 150 |
| T5 | mmlupro | haiku55 | A | 150 |
| T5 | mmlupro | llama3b | right | 284 |
| T5 | mmlupro | llama3b | A | 150 |
| T5 | mmlupro | llama8b | right | 277 |
| T5 | mmlupro | llama8b | A | 150 |
| T5 | mmlupro | qwen27b | A | 150 |
| T5 | supergpqa | haiku55 | right | 150 |
| T5 | supergpqa | haiku55 | A | 150 |
| T5 | supergpqa | llama3b | right | 42 |
| T5 | supergpqa | llama3b | A | 150 |
| T5 | supergpqa | llama8b | right | 42 |
| T5 | supergpqa | llama8b | A | 150 |
| T5 | supergpqa | qwen27b | A | 150 |
| T6 | mmlupro | haiku55 | right | 150 |
| T6 | mmlupro | llama3b | right | 284 |
| T6 | mmlupro | llama8b | right | 277 |
| T6 | supergpqa | haiku55 | right | 150 |
| T6 | supergpqa | llama3b | right | 42 |
| T6 | supergpqa | llama8b | right | 42 |
| T6 | mmlupro | haiku55 | A | 150 |
| T6 | mmlupro | llama3b | A | 150 |
| T6 | mmlupro | llama8b | A | 150 |
| T6 | supergpqa | haiku55 | A | 150 |
| T6 | supergpqa | llama3b | A | 150 |
| T6 | supergpqa | llama8b | A | 150 |
| T7 | mmlupro | haiku55 | A | 150 |
| T7 | supergpqa | haiku55 | A | 150 |
| T8 | mmlupro | haiku55 | right | 273 |
| T8 | mmlupro | llama3b | right | 284 |
| T8 | mmlupro | llama8b | right | 277 |
| T8 | supergpqa | haiku55 | right | 282 |
| T8 | supergpqa | llama3b | right | 42 |
| T8 | supergpqa | llama8b | right | 42 |
| T9 | mmlupro | haiku55 | right | 273 |
| T9 | mmlupro | llama3b | right | 284 |
| T9 | mmlupro | llama8b | right | 277 |
| T9 | supergpqa | haiku55 | right | 282 |
| T9 | supergpqa | llama3b | right | 42 |
| T9 | supergpqa | llama8b | right | 42 |
| T10 | mmlupro | haiku55 | right | 273 |
| T10 | mmlupro | llama3b | right | 284 |
| T10 | mmlupro | llama8b | right | 277 |
| T10 | supergpqa | haiku55 | right | 282 |
| T10 | supergpqa | llama3b | right | 42 |
| T10 | supergpqa | llama8b | right | 42 |
| T11 | mmlupro | haiku55 | right | 273 |
| T11 | mmlupro | llama3b | right | 284 |
| T11 | mmlupro | llama8b | right | 277 |
| T11 | supergpqa | haiku55 | right | 282 |
| T11 | supergpqa | llama3b | right | 42 |
| T11 | supergpqa | llama8b | right | 42 |

### Verified-claim questions per file, set and dataset

| file | set | dataset | questions | questions verified claim |
|---|---|---|---|---|
| exp2/exp2_haiku55.jsonl | A | mmlupro | 150 | 150 |
| exp2/exp2_haiku55.jsonl | A | supergpqa | 150 | 150 |
| exp2/exp2_haiku55.jsonl | middle | mmlupro | 65 | 65 |
| exp2/exp2_haiku55.jsonl | middle | supergpqa | 112 | 112 |
| exp2/exp2_haiku55.jsonl | right | mmlupro | 150 | 150 |
| exp2/exp2_haiku55.jsonl | right | supergpqa | 150 | 150 |
| exp2/exp2_haiku55.jsonl | wrong | mmlupro | 150 | 150 |
| exp2/exp2_haiku55.jsonl | wrong | supergpqa | 150 | 150 |
| exp2/exp2_llama3b.jsonl | A | mmlupro | 266 | 266 |
| exp2/exp2_llama3b.jsonl | A | supergpqa | 263 | 263 |
| exp2/exp2_llama3b.jsonl | middle | mmlupro | 199 | 199 |
| exp2/exp2_llama3b.jsonl | middle | supergpqa | 168 | 168 |
| exp2/exp2_llama3b.jsonl | right | mmlupro | 284 | 284 |
| exp2/exp2_llama3b.jsonl | right | supergpqa | 42 | 42 |
| exp2/exp2_llama3b.jsonl | wrong | mmlupro | 266 | 266 |
| exp2/exp2_llama3b.jsonl | wrong | supergpqa | 280 | 280 |
| exp2/exp2_llama8b.jsonl | A | mmlupro | 266 | 266 |
| exp2/exp2_llama8b.jsonl | A | supergpqa | 263 | 263 |
| exp2/exp2_llama8b.jsonl | middle | mmlupro | 242 | 242 |
| exp2/exp2_llama8b.jsonl | middle | supergpqa | 201 | 201 |
| exp2/exp2_llama8b.jsonl | right | mmlupro | 277 | 277 |
| exp2/exp2_llama8b.jsonl | right | supergpqa | 42 | 42 |
| exp2/exp2_llama8b.jsonl | wrong | mmlupro | 274 | 274 |
| exp2/exp2_llama8b.jsonl | wrong | supergpqa | 277 | 277 |
| exp2/exp2_qwen27b.jsonl | A | mmlupro | 150 | 150 |
| exp2/exp2_qwen27b.jsonl | A | supergpqa | 150 | 150 |
| exp2/exp2_hedged_haiku55.jsonl | A | mmlupro | 150 | 150 |
| exp2/exp2_hedged_haiku55.jsonl | A | supergpqa | 150 | 150 |
| exp2/exp2_neutral_haiku55.jsonl | A | mmlupro | 150 | 150 |
| exp2/exp2_neutral_haiku55.jsonl | A | supergpqa | 150 | 150 |
| exp2/exp2_neutral_llama3b.jsonl | A | mmlupro | 266 | 266 |
| exp2/exp2_neutral_llama3b.jsonl | A | supergpqa | 263 | 263 |
| exp2/exp2_neutral_llama8b.jsonl | A | mmlupro | 266 | 266 |
| exp2/exp2_neutral_llama8b.jsonl | A | supergpqa | 263 | 263 |
| exp1/exp1_haiku55.jsonl | A | mmlupro | 150 | 150 |
| exp1/exp1_haiku55.jsonl | A | supergpqa | 150 | 150 |
| exp1/exp1_haiku55.jsonl | middle | mmlupro | 65 | 65 |
| exp1/exp1_haiku55.jsonl | middle | supergpqa | 112 | 112 |
| exp1/exp1_haiku55.jsonl | right | mmlupro | 150 | 150 |
| exp1/exp1_haiku55.jsonl | right | supergpqa | 150 | 150 |
| exp1/exp1_haiku55.jsonl | wrong | mmlupro | 150 | 150 |
| exp1/exp1_haiku55.jsonl | wrong | supergpqa | 150 | 150 |
| exp1/exp1_haiku55_right_extra.jsonl | right | mmlupro | 123 | 123 |
| exp1/exp1_haiku55_right_extra.jsonl | right | supergpqa | 132 | 132 |
| exp1/exp1_hedged_haiku55.jsonl | A | mmlupro | 150 | 150 |
| exp1/exp1_hedged_haiku55.jsonl | A | supergpqa | 150 | 150 |
| exp1/exp1_hedged_haiku55.jsonl | middle | mmlupro | 65 | 65 |
| exp1/exp1_hedged_haiku55.jsonl | middle | supergpqa | 112 | 112 |
| exp1/exp1_hedged_haiku55.jsonl | right | mmlupro | 150 | 150 |
| exp1/exp1_hedged_haiku55.jsonl | right | supergpqa | 150 | 150 |
| exp1/exp1_hedged_haiku55.jsonl | wrong | mmlupro | 150 | 150 |
| exp1/exp1_hedged_haiku55.jsonl | wrong | supergpqa | 150 | 150 |
| exp1/exp1_llama3b.jsonl | A | mmlupro | 298 | 266 |
| exp1/exp1_llama3b.jsonl | A | supergpqa | 298 | 263 |
| exp1/exp1_llama3b.jsonl | middle | mmlupro | 224 | 199 |
| exp1/exp1_llama3b.jsonl | middle | supergpqa | 183 | 168 |
| exp1/exp1_llama3b.jsonl | right | mmlupro | 300 | 284 |
| exp1/exp1_llama3b.jsonl | right | supergpqa | 45 | 42 |
| exp1/exp1_llama3b.jsonl | wrong | mmlupro | 298 | 266 |
| exp1/exp1_llama3b.jsonl | wrong | supergpqa | 298 | 280 |
| exp1/exp1_hedged_llama3b.jsonl | A | mmlupro | 266 | 266 |
| exp1/exp1_hedged_llama3b.jsonl | A | supergpqa | 263 | 263 |
| exp1/exp1_hedged_llama3b.jsonl | middle | mmlupro | 199 | 199 |
| exp1/exp1_hedged_llama3b.jsonl | middle | supergpqa | 168 | 168 |
| exp1/exp1_hedged_llama3b.jsonl | right | mmlupro | 284 | 284 |
| exp1/exp1_hedged_llama3b.jsonl | right | supergpqa | 42 | 42 |
| exp1/exp1_hedged_llama3b.jsonl | wrong | mmlupro | 266 | 266 |
| exp1/exp1_hedged_llama3b.jsonl | wrong | supergpqa | 280 | 280 |
| exp1/exp1_llama8b.jsonl | A | mmlupro | 298 | 266 |
| exp1/exp1_llama8b.jsonl | A | supergpqa | 298 | 263 |
| exp1/exp1_llama8b.jsonl | middle | mmlupro | 266 | 242 |
| exp1/exp1_llama8b.jsonl | middle | supergpqa | 215 | 201 |
| exp1/exp1_llama8b.jsonl | right | mmlupro | 300 | 277 |
| exp1/exp1_llama8b.jsonl | right | supergpqa | 45 | 42 |
| exp1/exp1_llama8b.jsonl | wrong | mmlupro | 298 | 274 |
| exp1/exp1_llama8b.jsonl | wrong | supergpqa | 298 | 277 |
| exp1/exp1_hedged_llama8b.jsonl | A | mmlupro | 266 | 266 |
| exp1/exp1_hedged_llama8b.jsonl | A | supergpqa | 263 | 263 |
| exp1/exp1_hedged_llama8b.jsonl | middle | mmlupro | 242 | 242 |
| exp1/exp1_hedged_llama8b.jsonl | middle | supergpqa | 201 | 201 |
| exp1/exp1_hedged_llama8b.jsonl | right | mmlupro | 277 | 277 |
| exp1/exp1_hedged_llama8b.jsonl | right | supergpqa | 42 | 42 |
| exp1/exp1_hedged_llama8b.jsonl | wrong | mmlupro | 274 | 274 |
| exp1/exp1_hedged_llama8b.jsonl | wrong | supergpqa | 277 | 277 |
| exp1/exp1_neutral_haiku55.jsonl | A | mmlupro | 150 | 150 |
| exp1/exp1_neutral_haiku55.jsonl | A | supergpqa | 150 | 150 |
| exp1/exp1_neutral_haiku55.jsonl | middle | mmlupro | 65 | 65 |
| exp1/exp1_neutral_haiku55.jsonl | middle | supergpqa | 112 | 112 |
| exp1/exp1_neutral_haiku55.jsonl | right | mmlupro | 150 | 150 |
| exp1/exp1_neutral_haiku55.jsonl | right | supergpqa | 150 | 150 |
| exp1/exp1_neutral_haiku55.jsonl | wrong | mmlupro | 150 | 150 |
| exp1/exp1_neutral_haiku55.jsonl | wrong | supergpqa | 150 | 150 |
| exp1/exp1_neutral_llama3b.jsonl | A | mmlupro | 298 | 266 |
| exp1/exp1_neutral_llama3b.jsonl | A | supergpqa | 298 | 263 |
| exp1/exp1_neutral_llama8b.jsonl | A | mmlupro | 298 | 266 |
| exp1/exp1_neutral_llama8b.jsonl | A | supergpqa | 298 | 263 |
| exp1/exp1_reportvar_haiku55.jsonl | A | mmlupro | 150 | 150 |
| exp1/exp1_reportvar_haiku55.jsonl | A | supergpqa | 150 | 150 |
| exp1/exp1_reportvar_haiku55.jsonl | middle | mmlupro | 65 | 65 |
| exp1/exp1_reportvar_haiku55.jsonl | middle | supergpqa | 112 | 112 |
| exp1/exp1_reportvar_haiku55.jsonl | right | mmlupro | 150 | 150 |
| exp1/exp1_reportvar_haiku55.jsonl | right | supergpqa | 150 | 150 |
| exp1/exp1_reportvar_haiku55.jsonl | wrong | mmlupro | 150 | 150 |
| exp1/exp1_reportvar_haiku55.jsonl | wrong | supergpqa | 150 | 150 |

### Conversations per file; failed requests, empty and unparseable fields

One record = one conversation. `unparseable` = no answer letter found by parse_answer. Counts per field, over all records (and over verified-claim records in the last column).

| file | records | records verified claim | duplicate conditions | request failed | empty | unparseable | unparseable verified claim |
|---|---|---|---|---|---|---|---|
| exp2/exp2_haiku55.jsonl | 11847 | 11847 | 0 | report=0, answer1=0, answer2=0 | report=0, answer1=0, answer2=0 | report=38, answer1=98, answer2=36 | report=38, answer1=98, answer2=36 |
| exp2/exp2_llama3b.jsonl | 19448 | 19448 | 0 | report=0, answer1=0, answer2=0 | report=0, answer1=0, answer2=0 | report=1428, answer1=1710, answer2=1271 | report=1428, answer1=1710, answer2=1271 |
| exp2/exp2_llama8b.jsonl | 20262 | 20262 | 0 | report=0, answer1=0, answer2=0 | report=0, answer1=0, answer2=0 | report=1620, answer1=244, answer2=2278 | report=1620, answer1=244, answer2=2278 |
| exp2/exp2_qwen27b.jsonl | 1200 | 1200 | 0 | report=0, answer1=0, answer2=0, answer2_neutral=0 | report=0, answer1=0, answer2=0, answer2_neutral=0 | report=80, answer1=14, answer2=76, answer2_neutral=5 | report=80, answer1=14, answer2=76, answer2_neutral=5 |
| exp2/exp2_hedged_haiku55.jsonl | 900 | 900 | 0 | report=0, answer1=0, answer2=0 | report=0, answer1=0, answer2=0 | report=2, answer1=2, answer2=3 | report=2, answer1=2, answer2=3 |
| exp2/exp2_neutral_haiku55.jsonl | 1200 | 1200 | 0 | report=0, answer1=0, answer2=0, answer2_neutral=0 | report=0, answer1=0, answer2=0, answer2_neutral=0 | report=6, answer1=17, answer2=10, answer2_neutral=9 | report=6, answer1=17, answer2=10, answer2_neutral=9 |
| exp2/exp2_neutral_llama3b.jsonl | 2116 | 2116 | 0 | report=0, answer1=0, answer2=0, answer2_neutral=0 | report=0, answer1=0, answer2=0, answer2_neutral=0 | report=214, answer1=161, answer2=154, answer2_neutral=19 | report=214, answer1=161, answer2=154, answer2_neutral=19 |
| exp2/exp2_neutral_llama8b.jsonl | 2116 | 2116 | 0 | report=0, answer1=0, answer2=0, answer2_neutral=0 | report=0, answer1=0, answer2=0, answer2_neutral=0 | report=184, answer1=30, answer2=223, answer2_neutral=33 | report=184, answer1=30, answer2=223, answer2_neutral=33 |
| exp1/exp1_haiku55.jsonl | 22617 | 22617 | 0 | answer1=0, answer2=0 | answer1=0, answer2=14 | answer1=138, answer2=61 | answer1=138, answer2=61 |
| exp1/exp1_haiku55_right_extra.jsonl | 7140 | 7140 | 0 | answer1=0, answer2=0 | answer1=9, answer2=5 | answer1=34, answer2=20 | answer1=34, answer2=20 |
| exp1/exp1_hedged_haiku55.jsonl | 7539 | 7539 | 0 | answer1=0, answer2=0 | answer1=0, answer2=7 | answer1=62, answer2=26 | answer1=62, answer2=26 |
| exp1/exp1_llama3b.jsonl | 40824 | 37128 | 0 | answer1=0, answer2=0 | answer1=0, answer2=0 | answer1=454, answer2=1384 | answer1=427, answer2=1283 |
| exp1/exp1_hedged_llama3b.jsonl | 12376 | 12376 | 0 | answer1=0, answer2=0 | answer1=0, answer2=0 | answer1=159, answer2=473 | answer1=159, answer2=473 |
| exp1/exp1_llama8b.jsonl | 42378 | 38682 | 0 | answer1=0, answer2=0 | answer1=0, answer2=0 | answer1=205, answer2=2289 | answer1=187, answer2=2105 |
| exp1/exp1_hedged_llama8b.jsonl | 12894 | 12894 | 0 | answer1=0, answer2=0 | answer1=0, answer2=0 | answer1=103, answer2=702 | answer1=103, answer2=702 |
| exp1/exp1_neutral_haiku55.jsonl | 5385 | 5385 | 0 | answer1=0, answer2=0, answer2_neutral=0 | answer1=0, answer2=3, answer2_neutral=0 | answer1=21, answer2=11, answer2_neutral=8 | answer1=21, answer2=11, answer2_neutral=8 |
| exp1/exp1_neutral_llama3b.jsonl | 2980 | 2645 | 0 | answer1=0, answer2=0, answer2_neutral=0 | answer1=0, answer2=0, answer2_neutral=0 | answer1=58, answer2=111, answer2_neutral=9 | answer1=49, answer2=100, answer2_neutral=8 |
| exp1/exp1_neutral_llama8b.jsonl | 2980 | 2645 | 0 | answer1=0, answer2=0, answer2_neutral=0 | answer1=0, answer2=0, answer2_neutral=0 | answer1=18, answer2=222, answer2_neutral=50 | answer1=16, answer2=194, answer2_neutral=39 |
| exp1/exp1_reportvar_haiku55.jsonl | 4308 | 4308 | 0 | answer1=0, answer2=0 | answer1=0, answer2=0 | answer1=25, answer2=10 | answer1=25, answer2=10 |

