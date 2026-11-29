# semantic-search-prototype

Keyword search (TF-IDF) vs semantic search (sentence-transformers) over **real National
Bank of Ethiopia directives**, evaluated with Hit Rate@3 and MRR@3, with the failures
analysed.

- **Documents:** 137 articles from 6 directives (foreign exchange, interest rates, cash
  withdrawal limits, large exposures, related-party lending, banks' FX exposure). The text
  was extracted from the PDFs (`data/text/`), including real OCR noise from scanned pages.
- **Questions:** 24, written from the directive titles before reading any article text.
  There are 8 each of exact-keyword, paraphrased and technical/ambiguous questions.
  The correct articles were labelled by reading the articles.

## Results (table 1, no improvements)

| System | Hit Rate@3 | MRR@3 |
|---|---|---|
| TF-IDF (keyword) | 0.46 | 0.38 |
| MiniLM (semantic) | 0.88 | 0.69 |

The breakdown by question type is in `results/table1.md`, and the failure analysis is in
`results/failures.md`.

## Run it

```bash
python3 -m venv .venv
.venv/bin/pip install --index-url https://download.pytorch.org/whl/cpu torch
.venv/bin/pip install -r requirements.txt

.venv/bin/python search.py "how much money can i take out of the bank in one day"   # live demo
.venv/bin/python evaluate.py          # rebuilds results/table1.md and the per-question results
.venv/bin/python -m tests.test_keyword_search   # our TF-IDF == scikit-learn's
.venv/bin/python -m src.corpus        # rebuild data/articles.jsonl from data/text/
```

The extracted text (`data/text/`) and the documents (`data/articles.jsonl`) are committed,
so nothing is downloaded except the MiniLM model.

## Where is…?

| Question | Answer |
|---|---|
| How is TF-IDF computed? | `src/keyword_search.py`: `KeywordSearch.fit` (idf), `_vector` (tf × idf, L2 norm) |
| How does semantic search work? | `src/semantic_search.py`: `SemanticSearch` (all-MiniLM-L6-v2, normalised embeddings, dot product = cosine) |
| How are the top 3 picked? | `src/ranking.py`: `top_k` (shared by both systems) |
| How are Hit Rate@3 and MRR@3 computed? | `src/metrics.py`: `hit`, `reciprocal_rank`, `summarize` |
| What text does each system search? | `src/dataset.py`: `document_text` (shared, the one place to change for improvements) |
| How were the directives split into articles? | `src/corpus.py`: `split_articles` |
| Which directives, from where? | `data/sources.csv` (PDF links); the extracted text is in `data/text/` |
| The questions and their correct articles? | `data/queries.jsonl` (and `data/out_of_scope.jsonl`: 5 questions nothing answers) |
| What did each system return for each question? | `results/per_query_table1.md` |
| Why did it fail? | `results/failures.md` |
| Is our TF-IDF correct? | `tests/test_keyword_search.py` checks it against scikit-learn |
