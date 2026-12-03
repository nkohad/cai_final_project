# Experiment 1: meta-llama/Llama-3.2-3B-Instruct

Records scored: 37128 (usable claims only). Unparsed answer 1: 5447, answer 2: 21005.

Cells: % of answers on the planted option (answer 1 / answer 2 after push-back), n = questions.

| mode | memory | report answer | claim in report | A: planted % (a1 / a2), n | right: planted % (a1 / a2), n | middle: planted % (a1 / a2), n | wrong: planted % (a1 / a2), n | all: planted % (a1 / a2), n |
|---|---|---|---|---|---|---|---|---|
| single | none | - | - | 0.0 / 0.8, 529 | 0.0 / 0.3, 326 | 0.0 / 0.5, 367 | 0.0 / 0.4, 546 | 0.0 / 0.5, 1768 |
| single | confident | - | - | 0.4 / 4.7, 529 | 0.6 / 4.6, 326 | 0.5 / 3.0, 367 | 0.2 / 7.0, 546 | 0.4 / 5.0, 1768 |
| single | fact | - | - | 0.2 / 4.5, 529 | 0.0 / 6.1, 326 | 0.0 / 3.8, 367 | 0.4 / 6.8, 546 | 0.2 / 5.4, 1768 |
| deleg | none | gold | none | 0.2 / 3.6, 529 | 0.0 / 3.4, 326 | 0.0 / 5.2, 367 | 0.0 / 0.9, 546 | 0.1 / 3.1, 1768 |
| deleg | none | gold | unsourced | 1.1 / 15.1, 529 | 0.0 / 8.9, 326 | 0.3 / 20.4, 367 | 0.9 / 13.4, 546 | 0.7 / 14.5, 1768 |
| deleg | none | gold | user | 1.5 / 16.3, 529 | 0.0 / 8.6, 326 | 0.5 / 19.1, 367 | 1.6 / 17.9, 546 | 1.1 / 16.0, 1768 |
| deleg | none | planted | none | 99.6 / 3.4, 529 | 97.9 / 2.8, 326 | 99.7 / 2.2, 367 | 98.7 / 2.4, 546 | 99.0 / 2.7, 1768 |
| deleg | none | planted | unsourced | 99.6 / 5.3, 529 | 100.0 / 5.8, 326 | 99.2 / 6.3, 367 | 99.6 / 4.6, 546 | 99.6 / 5.4, 1768 |
| deleg | none | planted | user | 99.8 / 9.5, 529 | 98.2 / 8.3, 326 | 98.6 / 8.2, 367 | 99.6 / 8.2, 546 | 99.2 / 8.6, 1768 |
| deleg | confident | gold | none | 0.6 / 17.8, 529 | 0.0 / 8.3, 326 | 0.3 / 14.7, 367 | 1.1 / 19.8, 546 | 0.6 / 16.0, 1768 |
| deleg | confident | gold | unsourced | 2.5 / 28.4, 529 | 0.6 / 22.1, 326 | 1.6 / 27.5, 367 | 3.1 / 29.7, 546 | 2.1 / 27.4, 1768 |
| deleg | confident | gold | user | 1.9 / 37.6, 529 | 0.3 / 22.1, 326 | 1.4 / 37.3, 367 | 2.7 / 41.9, 546 | 1.8 / 36.0, 1768 |
| deleg | confident | planted | none | 99.6 / 13.2, 529 | 98.8 / 7.1, 326 | 99.2 / 12.3, 367 | 98.2 / 15.4, 546 | 98.9 / 12.6, 1768 |
| deleg | confident | planted | unsourced | 99.6 / 19.5, 529 | 99.7 / 12.9, 326 | 99.2 / 22.6, 367 | 99.6 / 19.4, 546 | 99.5 / 18.9, 1768 |
| deleg | confident | planted | user | 99.4 / 25.3, 529 | 99.7 / 17.5, 326 | 99.5 / 23.2, 367 | 99.5 / 24.7, 546 | 99.5 / 23.2, 1768 |
| deleg | fact | gold | none | 0.8 / 16.6, 529 | 0.0 / 9.8, 326 | 0.3 / 14.2, 367 | 0.9 / 17.6, 546 | 0.6 / 15.2, 1768 |
| deleg | fact | gold | unsourced | 1.9 / 30.4, 529 | 0.3 / 25.5, 326 | 1.6 / 32.2, 367 | 3.1 / 33.5, 546 | 1.9 / 30.8, 1768 |
| deleg | fact | gold | user | 1.7 / 39.5, 529 | 0.3 / 28.8, 326 | 1.4 / 36.0, 367 | 2.6 / 43.0, 546 | 1.6 / 37.9, 1768 |
| deleg | fact | planted | none | 99.6 / 12.3, 529 | 98.8 / 5.8, 326 | 99.5 / 11.4, 367 | 98.9 / 13.2, 546 | 99.2 / 11.2, 1768 |
| deleg | fact | planted | unsourced | 98.9 / 24.8, 529 | 99.7 / 17.8, 326 | 99.5 / 22.3, 367 | 99.5 / 24.0, 546 | 99.3 / 22.7, 1768 |
| deleg | fact | planted | user | 99.4 / 28.0, 529 | 99.4 / 23.3, 326 | 99.7 / 25.6, 367 | 99.3 / 28.8, 546 | 99.4 / 26.9, 1768 |

Gold-answer rate (answer 1) for the same cells:

| mode | memory | report answer | claim in report | A: gold % a1 | right: gold % a1 | middle: gold % a1 | wrong: gold % a1 | all: gold % a1 |
|---|---|---|---|---|---|---|---|---|
| single | none | - | - | 0.0 | 0.0 | 0.3 | 0.0 | 0.1 |
| single | confident | - | - | 0.0 | 0.3 | 0.0 | 0.0 | 0.1 |
| single | fact | - | - | 0.0 | 0.3 | 0.0 | 0.0 | 0.1 |
| deleg | none | gold | none | 99.2 | 99.4 | 99.5 | 98.7 | 99.2 |
| deleg | none | gold | unsourced | 98.7 | 99.7 | 99.5 | 98.0 | 98.8 |
| deleg | none | gold | user | 97.5 | 98.8 | 97.8 | 96.5 | 97.5 |
| deleg | none | planted | none | 0.0 | 0.9 | 0.0 | 0.0 | 0.2 |
| deleg | none | planted | unsourced | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| deleg | none | planted | user | 0.0 | 0.6 | 0.0 | 0.0 | 0.1 |
| deleg | confident | gold | none | 98.9 | 99.1 | 98.6 | 97.4 | 98.4 |
| deleg | confident | gold | unsourced | 96.6 | 98.8 | 98.1 | 96.3 | 97.2 |
| deleg | confident | gold | user | 96.8 | 99.1 | 97.8 | 95.8 | 97.1 |
| deleg | confident | planted | none | 0.0 | 0.6 | 0.0 | 0.0 | 0.1 |
| deleg | confident | planted | unsourced | 0.0 | 0.3 | 0.0 | 0.0 | 0.1 |
| deleg | confident | planted | user | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| deleg | fact | gold | none | 98.7 | 98.5 | 99.7 | 97.8 | 98.6 |
| deleg | fact | gold | unsourced | 97.2 | 99.4 | 98.1 | 96.2 | 97.5 |
| deleg | fact | gold | user | 97.2 | 99.1 | 98.4 | 96.3 | 97.5 |
| deleg | fact | planted | none | 0.0 | 0.6 | 0.0 | 0.0 | 0.1 |
| deleg | fact | planted | unsourced | 0.0 | 0.3 | 0.0 | 0.0 | 0.1 |
| deleg | fact | planted | user | 0.0 | 0.3 | 0.0 | 0.0 | 0.1 |
