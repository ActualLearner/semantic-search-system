# table2_depth10

643 documents, 40 labelled questions, k = 3.
Index build time: TF-IDF 0.1 s, MiniLM 26.0 s, TF-IDF (with headers) 0.1 s, MiniLM (with headers) 27.8 s, MiniLM + reranker (section only) 0.0 s, MiniLM + reranker (with headers) 0.0 s, Hybrid (RRF) 0.0 s
Search time per question: TF-IDF 10.3 ms, MiniLM 125.3 ms, TF-IDF (with headers) 11.5 ms, MiniLM (with headers) 127.5 ms, MiniLM + reranker (section only) 642.9 ms, MiniLM + reranker (with headers) 665.0 ms, Hybrid (RRF) 152.6 ms

| System | Questions | Hit Rate@3 | MRR@3 |
|---|---|---|---|
| TF-IDF | 40 | 0.53 | 0.47 |
| MiniLM | 40 | 0.78 | 0.70 |
| TF-IDF (with headers) | 40 | 0.50 | 0.43 |
| MiniLM (with headers) | 40 | 0.75 | 0.71 |
| MiniLM + reranker (section only) | 40 | 0.78 | 0.69 |
| MiniLM + reranker (with headers) | 40 | 0.82 | 0.76 |
| Hybrid (RRF) | 40 | 0.68 | 0.55 |

By question type (Hit Rate@3 / MRR@3):

| Type | Questions | TF-IDF | MiniLM | TF-IDF (with headers) | MiniLM (with headers) | MiniLM + reranker (section only) | MiniLM + reranker (with headers) | Hybrid (RRF) |
|---|---|---|---|---|---|---|---|---|
| exact | 12 | 0.67 / 0.62 | 0.83 / 0.83 | 0.75 / 0.65 | 0.92 / 0.86 | 0.83 / 0.79 | 0.92 / 0.92 | 0.75 / 0.75 |
| paraphrase | 14 | 0.29 / 0.24 | 0.71 / 0.57 | 0.21 / 0.14 | 0.64 / 0.61 | 0.64 / 0.52 | 0.64 / 0.51 | 0.64 / 0.36 |
| technical | 14 | 0.64 / 0.57 | 0.79 / 0.70 | 0.57 / 0.54 | 0.71 / 0.68 | 0.86 / 0.76 | 0.93 / 0.88 | 0.64 / 0.56 |

Compared with MiniLM, question by question (a question is fixed if it was a miss and is now a hit):

| System | Fixed | Broken | Sign test p | Ranked higher / lower | Search time per question | Fixed questions | Broken questions |
|---|---|---|---|---|---|---|---|
| TF-IDF | 2 | 12 | 0.01 | 5 / 14 | 10 ms | q10, q16 | q01, q08, q09, q12, q13, q15, q20, q22, q24, n05, n06, n09 |
| TF-IDF (with headers) | 2 | 13 | 0.01 | 5 / 16 | 12 ms | q05, q10 | q01, q08, q09, q12, q13, q15, q20, q22, q24, n05, n06, n09, o05 |
| MiniLM (with headers) | 3 | 4 | 1.00 | 6 / 5 | 128 ms | q03, q05, q16 | q09, q18, n08, n13 |
| MiniLM + reranker (section only) | 3 | 3 | 1.00 | 6 / 4 | 643 ms | q16, n02, n12 | q09, q18, n06 |
| MiniLM + reranker (with headers) | 4 | 2 | 0.69 | 6 / 3 | 665 ms | q03, q16, n02, n12 | q09, n06 |
| Hybrid (RRF) | 2 | 6 | 0.29 | 5 / 10 | 153 ms | q10, q16 | q01, q08, q15, q18, q20, q24 |

Compared with MiniLM + reranker (section only), question by question (a question is fixed if it was a miss and is now a hit):

| System | Fixed | Broken | Sign test p | Ranked higher / lower | Search time per question | Fixed questions | Broken questions |
|---|---|---|---|---|---|---|---|
| MiniLM + reranker (with headers) | 2 | 0 | 0.50 | 7 / 2 | 665 ms | q03, q18 | - |
