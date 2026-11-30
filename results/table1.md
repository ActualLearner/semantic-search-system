# table1

643 documents, 40 labelled questions, k = 3.
Index build time: TF-IDF 0.1 s, MiniLM 21.0 s
Search time per question: TF-IDF 10.6 ms, MiniLM 122.6 ms

| System | Questions | Hit Rate@3 | MRR@3 |
|---|---|---|---|
| TF-IDF | 40 | 0.53 | 0.47 |
| MiniLM | 40 | 0.78 | 0.70 |

By question type (Hit Rate@3 / MRR@3):

| Type | Questions | TF-IDF | MiniLM |
|---|---|---|---|
| exact | 12 | 0.67 / 0.62 | 0.83 / 0.83 |
| paraphrase | 14 | 0.29 / 0.24 | 0.71 / 0.57 |
| technical | 14 | 0.64 / 0.57 | 0.79 / 0.70 |
