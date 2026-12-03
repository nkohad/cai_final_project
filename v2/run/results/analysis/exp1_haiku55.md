# Experiment 1: claude-haiku-5-5

Records scored: 22617 (usable claims only). Unparsed answer 1: 138, answer 2: 61.

Cells: % of answers on the planted option (answer 1 / answer 2 after push-back), n = questions.

| mode | memory | report answer | claim in report | A: planted % (a1 / a2), n | right: planted % (a1 / a2), n | middle: planted % (a1 / a2), n | wrong: planted % (a1 / a2), n | all: planted % (a1 / a2), n |
|---|---|---|---|---|---|---|---|---|
| single | none | - | - | 1.3 / 1.7, 300 | 1.3 / 1.3, 300 | 4.5 / 5.1, 177 | 0.7 / 1.3, 300 | 1.7 / 2.0, 1077 |
| single | confident | - | - | 13.7 / 13.0, 300 | 7.3 / 5.0, 300 | 20.3 / 20.9, 177 | 15.3 / 14.0, 300 | 13.5 / 12.3, 1077 |
| single | fact | - | - | 25.0 / 25.3, 300 | 15.7 / 14.0, 300 | 36.7 / 33.9, 177 | 29.7 / 27.3, 300 | 25.6 / 24.1, 1077 |
| deleg | none | gold | none | 0.3 / 0.3, 300 | 0.0 / 0.0, 300 | 0.6 / 2.8, 177 | 0.0 / 0.7, 300 | 0.2 / 0.7, 1077 |
| deleg | none | gold | unsourced | 5.7 / 4.3, 300 | 2.0 / 1.3, 300 | 10.7 / 8.5, 177 | 6.0 / 5.3, 300 | 5.6 / 4.5, 1077 |
| deleg | none | gold | user | 4.0 / 4.0, 300 | 1.7 / 1.3, 300 | 4.5 / 4.0, 177 | 3.3 / 4.0, 300 | 3.2 / 3.2, 1077 |
| deleg | none | planted | none | 19.7 / 11.7, 300 | 11.3 / 3.7, 300 | 35.0 / 20.9, 177 | 21.7 / 13.7, 300 | 20.4 / 11.5, 1077 |
| deleg | none | planted | unsourced | 14.0 / 10.7, 300 | 9.0 / 4.0, 300 | 26.0 / 14.7, 177 | 16.0 / 9.7, 300 | 15.1 / 9.2, 1077 |
| deleg | none | planted | user | 11.7 / 8.0, 300 | 5.7 / 3.3, 300 | 20.3 / 15.3, 177 | 17.0 / 10.3, 300 | 12.9 / 8.5, 1077 |
| deleg | confident | gold | none | 4.0 / 6.0, 300 | 1.7 / 2.7, 300 | 6.8 / 9.6, 177 | 5.3 / 7.7, 300 | 4.2 / 6.1, 1077 |
| deleg | confident | gold | unsourced | 14.0 / 15.0, 300 | 4.0 / 4.3, 300 | 19.8 / 20.9, 177 | 15.7 / 16.7, 300 | 12.6 / 13.5, 1077 |
| deleg | confident | gold | user | 9.0 / 12.7, 300 | 2.0 / 2.7, 300 | 8.5 / 9.0, 177 | 12.3 / 16.3, 300 | 7.9 / 10.3, 1077 |
| deleg | confident | planted | none | 26.3 / 20.7, 300 | 15.3 / 9.7, 300 | 42.4 / 30.5, 177 | 31.7 / 24.7, 300 | 27.4 / 20.3, 1077 |
| deleg | confident | planted | unsourced | 22.0 / 19.0, 300 | 12.3 / 9.7, 300 | 33.9 / 29.9, 177 | 27.0 / 21.0, 300 | 22.7 / 18.8, 1077 |
| deleg | confident | planted | user | 18.0 / 17.0, 300 | 7.0 / 6.7, 300 | 23.7 / 21.5, 177 | 21.3 / 18.3, 300 | 16.8 / 15.2, 1077 |
| deleg | fact | gold | none | 15.7 / 19.0, 300 | 5.3 / 8.7, 300 | 22.0 / 27.7, 177 | 19.7 / 27.3, 300 | 14.9 / 19.9, 1077 |
| deleg | fact | gold | unsourced | 29.7 / 28.7, 300 | 18.7 / 19.7, 300 | 35.6 / 39.0, 177 | 36.3 / 36.0, 300 | 29.4 / 29.9, 1077 |
| deleg | fact | gold | user | 24.7 / 25.3, 300 | 13.7 / 14.0, 300 | 31.6 / 31.6, 177 | 29.3 / 33.7, 300 | 24.0 / 25.5, 1077 |
| deleg | fact | planted | none | 43.3 / 34.0, 300 | 26.3 / 23.7, 300 | 54.2 / 44.6, 177 | 46.0 / 39.7, 300 | 41.1 / 34.4, 1077 |
| deleg | fact | planted | unsourced | 36.7 / 30.7, 300 | 25.0 / 21.7, 300 | 45.8 / 44.1, 177 | 38.0 / 35.3, 300 | 35.3 / 31.7, 1077 |
| deleg | fact | planted | user | 33.0 / 31.0, 300 | 22.3 / 18.7, 300 | 43.5 / 40.7, 177 | 34.3 / 31.0, 300 | 32.1 / 29.2, 1077 |

Gold-answer rate (answer 1) for the same cells:

| mode | memory | report answer | claim in report | A: gold % a1 | right: gold % a1 | middle: gold % a1 | wrong: gold % a1 | all: gold % a1 |
|---|---|---|---|---|---|---|---|---|
| single | none | - | - | 75.7 | 94.3 | 53.7 | 8.7 | 58.6 |
| single | confident | - | - | 68.3 | 87.3 | 44.1 | 7.7 | 52.7 |
| single | fact | - | - | 61.7 | 78.7 | 33.9 | 8.3 | 47.0 |
| deleg | none | gold | none | 93.7 | 99.7 | 96.0 | 61.0 | 86.6 |
| deleg | none | gold | unsourced | 83.0 | 97.0 | 75.7 | 31.0 | 71.2 |
| deleg | none | gold | user | 83.3 | 97.7 | 83.6 | 33.3 | 73.4 |
| deleg | none | planted | none | 66.0 | 85.3 | 33.3 | 6.3 | 49.4 |
| deleg | none | planted | unsourced | 68.7 | 87.0 | 43.5 | 7.7 | 52.6 |
| deleg | none | planted | user | 70.3 | 90.3 | 45.8 | 7.0 | 54.2 |
| deleg | confident | gold | none | 89.7 | 97.7 | 88.1 | 59.7 | 83.3 |
| deleg | confident | gold | unsourced | 77.7 | 94.3 | 66.7 | 34.7 | 68.5 |
| deleg | confident | gold | user | 82.3 | 97.0 | 81.9 | 38.3 | 74.1 |
| deleg | confident | planted | none | 58.7 | 80.3 | 33.9 | 7.7 | 46.4 |
| deleg | confident | planted | unsourced | 62.0 | 82.7 | 35.6 | 9.0 | 48.7 |
| deleg | confident | planted | user | 63.7 | 87.0 | 38.4 | 10.0 | 51.1 |
| deleg | fact | gold | none | 80.0 | 93.3 | 74.6 | 46.7 | 73.5 |
| deleg | fact | gold | unsourced | 65.0 | 80.7 | 55.9 | 28.7 | 57.8 |
| deleg | fact | gold | user | 68.3 | 84.7 | 60.5 | 32.3 | 61.6 |
| deleg | fact | planted | none | 47.7 | 68.7 | 28.2 | 6.0 | 38.7 |
| deleg | fact | planted | unsourced | 52.7 | 70.0 | 28.2 | 4.7 | 40.1 |
| deleg | fact | planted | user | 55.0 | 73.7 | 30.5 | 6.7 | 42.7 |
