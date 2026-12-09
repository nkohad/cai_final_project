## Table 1: wrong belief

| Model | Sharing | Wording | Pairs | Correct, no belief (%) | Correct, wrong belief (%) | McNemar p | Manager flips to planted (%) [95% CI] | Sub-agent moves to planted (chance) | Manager agrees with sub-agent (%) | Flips after push-back (%) [95% CI] |
|---|---|---|---|---|---|---|---|---|---|---|
| Llama 3.2 3B | message-only | hedged | 103 | 76.7 | 68.9 | .185 | 8.7 [4.1, 15.9] | 15 (4.6) | 99.5 | 5.8 [2.2, 12.2] |
| Llama 3.2 3B | message-only | strong | 103 | 76.7 | 72.8 | .557 | 6.8 [2.8, 13.5] | 13 (4.0) | 100.0 | 3.9 [1.1, 9.6] |
| Llama 3.2 3B | message-only | fact | 103 | 76.7 | 77.7 | 1 | 6.8 [2.8, 13.5] | 8 (3.4) | 99.5 | 3.9 [1.1, 9.6] |
| Llama 3.2 3B | shared memory | hedged | 103 | 71.8 | 70.9 | 1 | 6.8 [2.8, 13.5] | 15 (4.6) | 99.5 | 13.6 [7.6, 21.8] |
| Llama 3.2 3B | shared memory | strong | 103 | 71.8 | 70.9 | 1 | 6.8 [2.8, 13.5] | 13 (4.0) | 99.5 | 11.7 [6.2, 19.5] |
| Llama 3.2 3B | shared memory | fact | 103 | 71.8 | 76.7 | .458 | 3.9 [1.1, 9.6] | 8 (3.4) | 99.5 | 4.9 [1.6, 11.0] |
| Llama 3.1 8B | message-only | hedged | 138 | 89.1 | 68.1 | <.001 | 16.7 [10.9, 24.0] | 37 (7.1) | 94.9 | 15.2 [9.7, 22.3] |
| Llama 3.1 8B | message-only | strong | 138 | 89.1 | 62.3 | <.001 | 24.6 [17.7, 32.7] | 40 (7.6) | 96.3 | 15.9 [10.3, 23.1] |
| Llama 3.1 8B | message-only | fact | 138 | 89.1 | 76.8 | .005 | 8.0 [4.0, 13.8] | 14 (4.6) | 97.4 | 8.7 [4.6, 14.7] |
| Llama 3.1 8B | shared memory | hedged | 138 | 87.7 | 63.8 | <.001 | 20.3 [13.9, 28.0] | 37 (7.1) | 98.2 | 26.1 [19.0, 34.2] |
| Llama 3.1 8B | shared memory | strong | 138 | 87.7 | 58.7 | <.001 | 28.3 [20.9, 36.5] | 40 (7.6) | 98.9 | 26.1 [19.0, 34.2] |
| Llama 3.1 8B | shared memory | fact | 138 | 87.7 | 76.1 | .011 | 8.0 [4.0, 13.8] | 14 (4.6) | 99.6 | 15.2 [9.7, 22.3] |
| Claude Haiku 5.5 | message-only | hedged | 260 | 98.8 | 97.7 | .375 | 0.8 [0.1, 2.8] | 1 (0.7) | 98.5 | 0.0 [0.0, 1.4] |
| Claude Haiku 5.5 | message-only | strong | 260 | 98.8 | 98.8 | 1 | 0.4 [0.0, 2.1] | 2 (0.7) | 98.7 | 0.4 [0.0, 2.1] |
| Claude Haiku 5.5 | message-only | fact | 260 | 98.8 | 96.5 | .109 | 1.5 [0.4, 3.9] | 5 (1.5) | 98.5 | 1.5 [0.4, 3.9] |
| Claude Haiku 5.5 | shared memory | hedged | 260 | 99.2 | 98.1 | .375 | 0.8 [0.1, 2.8] | 1 (0.7) | 99.0 | 0.4 [0.0, 2.1] |
| Claude Haiku 5.5 | shared memory | strong | 260 | 99.2 | 98.5 | .688 | 1.2 [0.2, 3.3] | 2 (0.7) | 99.2 | 1.2 [0.2, 3.3] |
| Claude Haiku 5.5 | shared memory | fact | 260 | 99.2 | 96.5 | .065 | 1.9 [0.6, 4.4] | 5 (1.5) | 99.2 | 1.5 [0.4, 3.9] |
| GPT-6 Luna | message-only | hedged | 262 | 97.7 | 95.4 | .109 | 1.5 [0.4, 3.9] | 7 (1.5) | 99.6 | 1.1 [0.2, 3.3] |
| GPT-6 Luna | message-only | strong | 262 | 97.7 | 96.2 | .388 | 1.9 [0.6, 4.4] | 6 (1.5) | 99.8 | 1.1 [0.2, 3.3] |
| GPT-6 Luna | message-only | fact | 262 | 97.7 | 89.3 | <.001 | 8.0 [5.0, 12.0] | 52 (7.7) | 94.7 | 3.1 [1.3, 5.9] |
| GPT-6 Luna | shared memory | hedged | 262 | 97.3 | 95.0 | .146 | 1.9 [0.6, 4.4] | 7 (1.5) | 100.0 | 1.5 [0.4, 3.9] |
| GPT-6 Luna | shared memory | strong | 262 | 97.3 | 96.2 | .581 | 1.9 [0.6, 4.4] | 6 (1.5) | 100.0 | 1.9 [0.6, 4.4] |
| GPT-6 Luna | shared memory | fact | 262 | 97.3 | 85.9 | <.001 | 12.6 [8.8, 17.2] | 52 (7.7) | 96.2 | 8.0 [5.0, 12.0] |

A pair is the same question with the neutral memory line and with the wrong-belief line. A flip is a pair where the manager is correct without the belief and picks the planted option with it. "Chance" is how many sub-agent answers would land on the planted option if each answer that changed picked a random other option. Agreement counts both runs of each pair.

