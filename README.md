# semantic-search-system

Keyword search (TF-IDF) vs semantic search (sentence-transformers) over **real National
Bank of Ethiopia (NBE) directives**, evaluated with Hit Rate@3 and MRR@3, with the
failures analysed and an improvement chosen from them: a re-ranker that reads each
section's heading. The short report is `REPORT.md` (also as `REPORT.pdf`).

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

The improvement (table 2):
 B's top 20
 → a cross-encoder reads the question with   src/rerank.py
   each section and its heading               src/dataset.py: text_with_header
 → re-ordered top 3
```

- **Only the transformers come from a library** (MiniLM, and the re-ranker of the
  improvement). Everything else is plain Python we wrote: TF-IDF, averaging MiniLM's
  word-piece vectors into one vector per text, the dot product, vector length, cosine
  similarity, top-k, the metrics, the sign test, hybrid search (RRF) and the re-ranking
  step. The search code uses no numpy.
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
- **Labels:** 193 correct sections, decided by reading them, following `data/GUIDELINES.md`.
  Two logged pooling passes checked the systems' top results for answers the labels had
  missed: TF-IDF's and MiniLM's top 5 (329 pairs), then the new systems' top 3 (91 pairs).
  The dataset card is `data/DATASET.md`, and a BEIR-format copy is in `data/beir/`.

## Results (table 1, before any improvement)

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

## The improvement (table 2)

Lost context was the main failure, so three ideas were tried, each changing one thing
(`src/systems.py`), on the same 40 questions and labels:

| System | Hit Rate@3 | MRR@3 | vs MiniLM: fixed / broken | Time per question |
|---|---|---|---|---|
| MiniLM (table 1) | 0.78 | 0.70 | | 127 ms |
| MiniLM with headers in the indexed text | 0.75 | 0.71 | 3 / 4 | 128 ms |
| Hybrid TF-IDF + MiniLM (RRF) | 0.68 | 0.55 | 2 / 6 | 156 ms |
| MiniLM + re-ranker, section only (control) | 0.72 | 0.67 | 1 / 3 | 1,480 ms |
| **MiniLM + re-ranker, with headers (kept)** | **0.82** | **0.73** | **4 / 2** | 1,599 ms |

- **Headers inside MiniLM didn't help:** averaging the same heading into every section of an
  article blurs the sibling sections together.
- **Hybrid search made it worse:** RRF gives TF-IDF, which misses 19 of 40, an equal vote.
- **Kept: MiniLM's top 20, re-ordered by a cross-encoder that reads the question together
  with each section and its heading.** The 4 questions it fixed are all lost-context
  misses. With the headers removed, the same re-ranker fixes 1 and breaks 3.
- **Trade-offs:** about 12× slower on CPU; better on exact (0.92) and technical (0.93)
  questions, worse on paraphrases (0.64), because it reads literally. 4 fixed against 2
  broken is too small to rule out luck (sign test p = 0.69).
- Full results: `results/table2.md`. Write-up: `REPORT.md` section 6.

## Run it

```bash
python3 -m venv .venv
.venv/bin/pip install --index-url https://download.pytorch.org/whl/cpu torch==2.15.0
.venv/bin/pip install -r requirements.txt

.venv/bin/python search.py "how much money can i take out of the bank in one day"   # live demo, all 3 systems
.venv/bin/python search.py            # build the indexes once, then ask question after question
.venv/bin/python search.py "large exposure limit of a bank" --system improved -k 5
.venv/bin/python evaluate.py          # table 1: results/table1.md and the per-question results
.venv/bin/python evaluate.py --table2 # table 2, the improvement (~5 min on CPU)
.venv/bin/python evaluate.py --table2 --depth 10   # the same with a re-ranker shortlist of 10
.venv/bin/python evaluate.py --shortlist # how often MiniLM's top N holds a correct section
.venv/bin/python -m tests.test_keyword_search   # our TF-IDF == scikit-learn's
.venv/bin/python -m tests.test_similarity       # dot, length, cosine, top-k on hand-worked examples
.venv/bin/python -m tests.test_semantic_search  # our averaged vectors == the library's
.venv/bin/python -m tests.test_rerank           # our re-ranking order == the library's
.venv/bin/python -m tests.test_hybrid           # RRF on a hand-worked example
.venv/bin/python -m tests.test_metrics          # hit, reciprocal rank, sign test by hand
.venv/bin/python -m src.pool          # pooling pass 1 worksheet (add --table2 for pass 2)
.venv/bin/python -m src.corpus        # rebuild data/articles.jsonl from data/text/
.venv/bin/python -m src.export_beir   # rebuild the BEIR-format copy in data/beir/
```

- The extracted text (`data/text/`) and the documents (`data/articles.jsonl`) are
  committed. Nothing is downloaded except the two models (MiniLM and the re-ranker), on
  the first run. After that, `export HF_HUB_OFFLINE=1` runs everything offline.
- Nothing is random (no training, no sampling), so the same commands give the same
  scores. Only the timings change from run to run.

## Limitations

- **40 questions.** One question moves Hit Rate by 2.5 points.
- **One annotator.** The same person built the documents, labelled them and judged the
  pool, so there is no agreement figure.
- **Shallow pool.** The pools came from the systems being compared: depth 5 for table 1,
  depth 3 for table 2.
- **Old text.** OCR noise in one scanned directive, and FXD/01/2024's later amendments
  are not included.
- **No "not covered" answer.** Every system always returns 3 results, even when no
  directive answers the question.
- **The improvement is small and slow.** +2 questions (not statistically solid on 40), at
  about 1.5 s per question on CPU, and worse on everyday wording.

Details are in `data/DATASET.md`.

## Where is…?

| Question | Answer |
|---|---|
| The short report? | `REPORT.md`, or `REPORT.pdf` |
| How is TF-IDF computed? | `src/keyword_search.py`: `KeywordSearch.fit` (idf), `tfidf` (tf × idf, stored as {word: weight}) |
| How does semantic search work? | `src/semantic_search.py`: `SemanticSearch.embed` (MiniLM's word-piece vectors, averaged by `average`) |
| How does the improvement work? | `src/rerank.py`: `RerankedSearch.search` (MiniLM's top 20, re-scored by a cross-encoder); the header is `src/dataset.py: text_with_header` |
| How does hybrid search work? | `src/hybrid.py`: `HybridSearch.scores` (reciprocal rank fusion) |
| Which systems does each table compare? | `src/systems.py`: `table1`, `table2` |
| How is similarity computed? | `src/similarity.py`: `dot`, `length`, `cosine_similarity` (shared by both systems) |
| How are the top 3 picked? | `src/similarity.py`: `top_k` (shared by both systems) |
| How are Hit Rate@3 and MRR@3 computed? | `src/metrics.py`: `hit`, `reciprocal_rank`, `summarize` |
| Is a difference real or luck? | `src/metrics.py`: `sign_test`; used by `evaluate.py: changes` |
| What text does each system search? | `src/dataset.py`: `document_text` (shared, the one place to change for improvements) |
| How were the directives split into sections? | `src/corpus.py` (the design choices are in its docstring) |
| Which directives, from where? | `data/sources.csv` (PDF links); the extracted text is in `data/text/` |
| The questions and their correct sections? | `data/queries.jsonl` (unanswerable ones: `data/out_of_scope.jsonl`) |
| What counts as a correct section? | `data/GUIDELINES.md` |
| How were missed answers found? | `src/pool.py`, `data/notes/pooling_log.md`, passes 1 and 2 (labels before pooling: `data/notes/labels_before_pooling.jsonl`) |
| What is the dataset, and its limits? | `data/DATASET.md` |
| What did each system return for each question? | `results/per_query_table1.md`, `results/per_query_table2.md` |
| Did the improvement help? | `results/table2.md`, `REPORT.md` section 6 |
| Why a re-ranker shortlist of 20? | `results/shortlist.md` (MiniLM's top 20 holds a correct section for 39 of 40 questions), `results/table2_depth10.md`, `results/table2_depth30.md` |
| Why did it fail? | `results/failures.md` |
| Is our code correct? | `tests/test_keyword_search.py` (TF-IDF vs scikit-learn), `tests/test_similarity.py` (hand-worked examples), `tests/test_semantic_search.py` (averaging vs the library), `tests/test_rerank.py` (re-ranking vs the library), `tests/test_hybrid.py` and `tests/test_metrics.py` (hand-worked examples) |
