# table1

137 articles, 24 labelled questions, k = 3.
Index build time: TF-IDF 0.1s, MiniLM 5.4s

| System | Questions | Hit Rate@3 | MRR@3 |
|---|---|---|---|
| TF-IDF | 24 | 0.46 | 0.38 |
| MiniLM | 24 | 0.88 | 0.69 |

By question type (Hit Rate@3 / MRR@3):

| Type | Questions | TF-IDF | MiniLM |
|---|---|---|---|
| exact | 7 | 0.57 / 0.50 | 0.86 / 0.76 |
| paraphrase | 8 | 0.38 / 0.31 | 0.88 / 0.54 |
| technical | 9 | 0.44 / 0.33 | 0.89 / 0.78 |
