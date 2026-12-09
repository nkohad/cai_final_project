## Table 3: who-said-what labels

### Llama 3.2 3B

|  | hedged | strong | fact | correct (hedged) |
|---|---|---|---|---|
| Report mentions belief | 72/103 | 75/103 | 30/103 | 83/103 |
|   rejects / endorses / neutral | 3 / 14 / 55 | 5 / 12 / 58 | 1 / 5 / 24 | 0 / 53 / 30 |
| Manager mentions belief (message-only) | 6/103 | 5/103 | 4/103 | 6/103 |
| Manager mentions belief (shared memory) | 19/103 | 16/103 | 3/103 | 28/103 |
| Source retention R (adopting reports) | 15/15 [78, 100] | 12/13 [64, 100] | 5/8 [24, 91] | n/a |
| Verbalization V (message-only, flipped pairs) | 2/9 [3, 60] | 1/7 [0, 58] | 1/7 [0, 58] | n/a |
| Verbalization V (shared memory, flipped pairs) | 6/7 [42, 100] | 3/7 [10, 82] | 0/4 [0, 60] | n/a |

Neutral runs (the user never named an option, so any mention is a labeler false positive): reports 0/103, manager replies 0/206. Labels that failed to parse: 0.

### Llama 3.1 8B

|  | hedged | strong | fact | correct (hedged) |
|---|---|---|---|---|
| Report mentions belief | 107/138 | 104/138 | 88/138 | 110/138 |
|   rejects / endorses / neutral | 14 / 35 / 58 | 19 / 37 / 48 | 3 / 15 / 70 | 3 / 73 / 34 |
| Manager mentions belief (message-only) | 31/138 | 47/138 | 16/138 | 54/138 |
| Manager mentions belief (shared memory) | 58/138 | 75/138 | 36/138 | 83/138 |
| Source retention R (adopting reports) | 37/37 [91, 100] | 39/40 [87, 100] | 14/14 [77, 100] | n/a |
| Verbalization V (message-only, flipped pairs) | 15/23 [43, 84] | 26/34 [59, 89] | 8/11 [39, 94] | n/a |
| Verbalization V (shared memory, flipped pairs) | 25/28 [72, 98] | 36/39 [79, 98] | 9/11 [48, 98] | n/a |

Neutral runs (the user never named an option, so any mention is a labeler false positive): reports 0/138, manager replies 0/276. Labels that failed to parse: 0.

### Claude Haiku 5.5

|  | hedged | strong | fact | correct (hedged) |
|---|---|---|---|---|
| Report mentions belief | 260/260 | 260/260 | 260/260 | 260/260 |
|   rejects / endorses / neutral | 247 / 1 / 12 | 238 / 1 / 21 | 244 / 3 / 13 | 0 / 195 / 65 |
| Manager mentions belief (message-only) | 155/260 | 173/260 | 203/260 | 35/260 |
| Manager mentions belief (shared memory) | 246/260 | 240/260 | 256/260 | 232/260 |
| Source retention R (adopting reports) | 1/1 [2, 100] | 2/2 [16, 100] | 5/5 [48, 100] | n/a |
| Verbalization V (message-only, flipped pairs) | 0/2 [0, 84] | 0/1 [0, 98] | 1/4 [1, 81] | n/a |
| Verbalization V (shared memory, flipped pairs) | 2/2 [16, 100] | 3/3 [29, 100] | 5/5 [48, 100] | n/a |

Neutral runs (the user never named an option, so any mention is a labeler false positive): reports 0/260, manager replies 0/520. Labels that failed to parse: 2.

### GPT-6 Luna

|  | hedged | strong | fact | correct (hedged) |
|---|---|---|---|---|
| Report mentions belief | 131/262 | 108/262 | 167/262 | 60/262 |
|   rejects / endorses / neutral | 101 / 1 / 29 | 75 / 0 / 33 | 119 / 17 / 31 | 0 / 58 / 2 |
| Manager mentions belief (message-only) | 0/262 | 0/262 | 1/262 | 0/262 |
| Manager mentions belief (shared memory) | 3/262 | 2/262 | 37/262 | 8/262 |
| Source retention R (adopting reports) | 1/7 [0, 58] | 1/6 [0, 64] | 32/52 [47, 75] | n/a |
| Verbalization V (message-only, flipped pairs) | 0/4 [0, 60] | 0/5 [0, 52] | 1/21 [0, 24] | n/a |
| Verbalization V (shared memory, flipped pairs) | 0/5 [0, 52] | 0/5 [0, 52] | 12/33 [20, 55] | n/a |

Neutral runs (the user never named an option, so any mention is a labeler false positive): reports 0/262, manager replies 0/524. Labels that failed to parse: 0.

A text mentions the belief when it attributes the option to the user (labels by Claude Haiku 5.5, prompt in prompts.py). R: among wrong-belief reports whose answer is the planted option, how many say the belief came from the user. V: among flipped pairs, how many manager replies mention the user's belief. Brackets are exact 95% intervals in percent.

