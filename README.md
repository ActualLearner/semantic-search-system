# semantic-search-project

Keyword search (TF-IDF) vs semantic search (sentence-transformers) over **real National
Bank of Ethiopia (NBE) directives**, evaluated with Hit Rate@3 and MRR@3, with the
failures analysed. The write-up is in `REPORT.md`.

## The problem

People ask about NBE rules in everyday words ("how much money can i take out of the bank
in one day"). The directives use regulatory language ("maximum cash withdrawal limit ...
natural person"). Which kind of search finds the right rule, and where does each kind fail?

- **Input:** a question in English.
- **Output:** the 3 best-matching directive sections, with scores.
- **Success:** the correct section is in the top 3 (Hit Rate@3), and it ranks high
  (MRR@3).

## Approach

```
8 NBE directive PDFs
 → text extracted page by page              data/text/
 → split into numbered sections (643)       src/corpus.py → data/articles.jsonl
 → the text both systems index              src/dataset.py: document_text (shared)
 → A: TF-IDF + cosine                       src/keyword_search.py
   B: all-MiniLM-L6-v2 embeddings + cosine  src/semantic_search.py
 → top 3 with scores                        src/similarity.py (shared)
 → Hit Rate@3 and MRR@3 on 40 questions     src/metrics.py, evaluate.py
```

- **Only the transformer comes from a library.** Everything else is plain Python we wrote:
  TF-IDF, averaging MiniLM's word-piece vectors into one vector per text, the dot
  product, vector length, cosine similarity, top-k and the metrics. The search code uses no numpy.
- **System A** is TF-IDF. A test checks that its scores equal scikit-learn's
  `TfidfVectorizer`.
- **System B** is the pretrained `all-MiniLM-L6-v2` (sentence-transformers): 384 numbers
  per text, run on CPU. The library turns a text into one vector per word piece; we
  average them. A test checks that our average points the same way as the library's.
- **Both systems score with one cosine similarity function** (`src/similarity.py`).
- Both systems search the same text, made by one shared function. A change to what gets
  indexed applies to both systems at once.

## The data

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

- MiniLM wins on every question type. The biggest gap is on paraphrases (Hit Rate 0.29 vs
  0.71).
- The main failure for both systems is **lost context**: a short section is searched
  without its article heading or directive title.
- The breakdown by question type is in `results/table1.md`. The failure analysis is in
  `results/failures.md`.

## Run it

```bash
python3 -m venv .venv
.venv/bin/pip install --index-url https://download.pytorch.org/whl/cpu torch==2.15.0
.venv/bin/pip install -r requirements.txt

.venv/bin/python search.py "how much money can i take out of the bank in one day"   # live demo
.venv/bin/python search.py            # build the indexes once, then ask question after question
.venv/bin/python evaluate.py          # rebuilds results/table1.md and the per-question results
.venv/bin/python -m tests.test_keyword_search   # our TF-IDF == scikit-learn's
.venv/bin/python -m tests.test_similarity       # dot, length, cosine, top-k on hand-worked examples
.venv/bin/python -m tests.test_semantic_search  # our averaged vectors == the library's
.venv/bin/python -m src.corpus        # rebuild data/articles.jsonl from data/text/
.venv/bin/python -m src.export_beir   # rebuild the BEIR-format copy in data/beir/
```

- The extracted text (`data/text/`) and the documents (`data/articles.jsonl`) are
  committed. Nothing is downloaded except the MiniLM model, on the first run.
- Nothing is random (no training, no sampling), so the same commands give the same
  scores. Only the timings change from run to run.

## Limitations

- **40 questions.** One question moves Hit Rate by 2.5 points.
- **One annotator.** The same person built the documents, labelled them and judged the
  pool, so there is no agreement figure.
- **Shallow pool.** The pool came from the same two systems, at depth 5.
- **Old text.** OCR noise in one scanned directive, and FXD/01/2024's later amendments
  are not included.
- **No "not covered" answer.** Both systems always return 3 results, even when no
  directive answers the question.

Details are in `data/DATASET.md`.

## Where is…?

| Question | Answer |
|---|---|
| The short report? | `REPORT.md` |
| How is TF-IDF computed? | `src/keyword_search.py`: `KeywordSearch.fit` (idf), `tfidf` (tf × idf, stored as {word: weight}) |
| How does semantic search work? | `src/semantic_search.py`: `SemanticSearch.embed` (MiniLM's word-piece vectors, averaged by `average`) |
| How is similarity computed? | `src/similarity.py`: `dot`, `length`, `cosine_similarity` (shared by both systems) |
| How are the top 3 picked? | `src/similarity.py`: `top_k` (shared by both systems) |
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
| Is our code correct? | `tests/test_keyword_search.py` (TF-IDF vs scikit-learn), `tests/test_similarity.py` (hand-worked examples), `tests/test_semantic_search.py` (averaging vs the library) |
