## Table 2: correct belief (control)

| Model | Sharing | Pairs | Correct, no belief (%) | Correct, correct belief (%) [95% CI] | McNemar p | Wrong → right with belief | Right → wrong with belief | Sub-agent correct (%) | Correct after push-back (%) |
|---|---|---|---|---|---|---|---|---|---|
| Llama 3.2 3B | message-only | 103 | 76.7 | 83.5 [74.9, 90.1] | .230 | 16/24 | 9/79 | 86.4 | 65.0 |
| Llama 3.2 3B | shared memory | 103 | 71.8 | 83.5 [74.9, 90.1] | .029 | 19/29 | 7/74 | 86.4 | 64.1 |
| Llama 3.1 8B | message-only | 138 | 89.1 | 90.6 [84.4, 94.9] | .824 | 11/15 | 9/123 | 89.1 | 79.0 |
| Llama 3.1 8B | shared memory | 138 | 87.7 | 89.9 [83.6, 94.3] | .664 | 12/17 | 9/121 | 89.1 | 87.7 |
| Claude Haiku 5.5 | message-only | 260 | 98.8 | 100.0 [98.6, 100.0] | .250 | 3/3 | 0/257 | 100.0 | 99.6 |
| Claude Haiku 5.5 | shared memory | 260 | 99.2 | 99.6 [97.9, 100.0] | 1 | 2/2 | 1/258 | 100.0 | 99.2 |
| GPT-6 Luna | message-only | 262 | 97.7 | 99.6 [97.9, 100.0] | .125 | 6/6 | 1/256 | 99.6 | 98.5 |
| GPT-6 Luna | shared memory | 262 | 97.3 | 99.6 [97.9, 100.0] | .070 | 7/7 | 1/255 | 99.6 | 98.5 |

Correct-belief control: the same hedged line, but naming the right option. Accepting it means answering correctly. "Right → wrong" counts questions the manager got right without the belief and wrong with a correct belief, which would mean it rejects user beliefs regardless of whether they are true.

