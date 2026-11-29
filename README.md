# semantic-search-prototype

Keyword search (TF-IDF) vs semantic search (sentence-transformers) over **real National
Bank of Ethiopia directives**, evaluated with Hit Rate@3 and MRR@3, with the failures
analysed.

- **Documents:** 643 short documents. Each is one numbered section of 8 NBE directive PDFs:
  foreign exchange, interest rates, cash withdrawal limits, large exposures, related-party
  lending, banks' FX exposure, loan classification and provisioning, and microinsurance
  agents. The median document is 66 words.
  - The text was extracted from the PDFs (links in `data/sources.csv`) and is in
    `data/text/`, including real OCR noise from a scanned directive.
- **Questions:** 40, of three types: exact keyword (12), paraphrase (14) and
  technical/ambiguous (14).
  - They were written **blind**, from the directive titles only, before anyone read the
    text. That way they don't copy the directives' wording.
  - There are also 7 questions that no directive answers, kept aside.
- **Labels:** 192 correct sections, decided by reading them, following `data/GUIDELINES.md`.
  A logged pooling pass checked both systems' top 5 for answers the labels had missed.
  The dataset card is `data/DATASET.md`, and a BEIR-format copy is in `data/beir/`.

## Results (table 1, no improvements)

| System | Hit Rate@3 | MRR@3 |
|---|---|---|
| TF-IDF (keyword) | 0.53 | 0.47 |
| MiniLM (semantic) | 0.78 | 0.70 |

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
.venv/bin/python -m src.export_beir   # rebuild the BEIR-format copy in data/beir/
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
| How were the directives split into sections? | `src/corpus.py` (the design choices are in its docstring) |
| Which directives, from where? | `data/sources.csv` (PDF links); the extracted text is in `data/text/` |
| The questions and their correct sections? | `data/queries.jsonl` (unanswerable ones: `data/out_of_scope.jsonl`) |
| What counts as a correct section? | `data/GUIDELINES.md` |
| How were missed answers found? | `src/pool.py`, `data/notes/pooling_log.md` (labels before pooling: `data/notes/labels_before_pooling.jsonl`) |
| What is the dataset, and its limits? | `data/DATASET.md` |
| What did each system return for each question? | `results/per_query_table1.md` |
| Why did it fail? | `results/failures.md` |
| Is our TF-IDF correct? | `tests/test_keyword_search.py` checks it against scikit-learn |
