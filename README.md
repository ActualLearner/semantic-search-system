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
  improvement). Everything else is written by hand in plain Python: TF-IDF, averaging MiniLM's
  word-piece vectors into one vector per text, the dot product, vector length, cosine
  similarity, top-k, the metrics, the sign test, hybrid search (RRF) and the re-ranking
  step. The search code uses no numpy.
- **System A** is TF-IDF. A test checks that its scores equal scikit-learn's
  `TfidfVectorizer`.
- **System B** is the pretrained `all-MiniLM-L6-v2` (sentence-transformers): 384 numbers
  per text, run on CPU. The library turns a text into one vector per word piece, and the
  code averages them. A test checks that this average points the same way as the library's.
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
  - They were written **blind**, from the directive titles only, without reading the
    sections, and committed before labelling began. That way they don't copy the
    directives' wording.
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

## Setup

Requirements: Python 3.12 or newer (the pinned numpy needs it), about 1.5 GB of disk for the
environment, and a CPU (no GPU needed).

```bash
git clone https://github.com/ActualLearner/semantic-search-system.git
cd semantic-search-system
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt   # CPU-only PyTorch and the rest, a few minutes
.venv/bin/python -m tests                    # all tests, about 10 s
```

On Windows, use `.venv\Scripts\python` instead of `.venv/bin/python`. The first run
downloads the two models from Hugging Face (MiniLM and the re-ranker, about 90 MB each).
After that, `export HF_HUB_OFFLINE=1` runs everything offline.

## Usage

Ask a question and see each system's top 3 (about 40 s to load, then a second or two
per question):

```bash
.venv/bin/python search.py "large exposure limit of a bank"
.venv/bin/python search.py                        # no question: load once, then keep asking
.venv/bin/python search.py "..." --system improved -k 5   # one system, top 5
```

```
== TF-IDF
1. [0.279] SBB/96/2025:4.3  General Principles
...
== MiniLM
1. [0.683] SBB/87/2024:9.1  Policies and Procedures for Monitoring Large Exposures
...
== MiniLM + reranker (with headers)
1. [8.005] SBB/87/2024:4.1  Exposure Limits
     4.1 The aggregate sum of all exposures directly or indirectly held by a bank to a
     counterparty or a group of connected counterparties, shall at no time exceed twenty
     five percent (25%) of the total capital of the bank.
```

TF-IDF and MiniLM scores are cosine similarities. The re-ranker's are its raw scores: no
fixed range, higher means more relevant.

Reproduce every result in `results/`:

```bash
.venv/bin/python evaluate.py                       # table 1 (about 40 s)
.venv/bin/python evaluate.py --table2              # table 2, the improvement (about 5 min)
.venv/bin/python evaluate.py --table2 --depth 10   # table 2 with a re-ranker shortlist of 10
.venv/bin/python evaluate.py --shortlist           # how often MiniLM's top N holds a correct section
```

Rebuild the data from the extracted text (each gives the committed files back unchanged):

```bash
.venv/bin/python -m src.corpus        # data/articles.jsonl from data/text/
.venv/bin/python -m src.export_beir   # the BEIR-format copy in data/beir/
.venv/bin/python -m src.pool          # pooling worksheet, pass 1 (add --table2 for pass 2)
```

- The extracted text (`data/text/`) and the documents (`data/articles.jsonl`) are
  committed, so nothing needs the original PDFs.
- Nothing is random (no training, no sampling), so the same commands give the same
  scores. Only the timings change from run to run.

## Repository layout

```
search.py               live demo: ask a question, see each system's top results
evaluate.py             writes every table in results/

src/                    the code, grouped by role:
  searching:
    keyword_search.py   system A: TF-IDF
    semantic_search.py  system B: MiniLM
    rerank.py           the improvement: cross-encoder re-ranking of MiniLM's top 20
    hybrid.py           hybrid search (RRF), tested and not kept
    similarity.py       dot product, length, cosine similarity, top-k (shared by all)
  evaluating:
    systems.py          which systems each table compares
    metrics.py          Hit Rate@3, MRR@3 and the sign test
  building the dataset:
    corpus.py           splits the directive text into 643 sections
    dataset.py          loads sections and questions; the text each system reads
    pool.py             lists the systems' top results nobody has judged yet (label checking)
    export_beir.py      writes the BEIR-format copy

tests/                  checks against scikit-learn, the library, and hand-worked examples
data/                   directive text, sections, questions, labels, dataset card, notes
results/                tables 1 and 2, per-question results, failure analysis
REPORT.md, REPORT.pdf   the short report
```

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
| What text does each system search? | `src/dataset.py`: `document_text` (the section only), `text_with_header` (with its heading, table 2) |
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
| How is the code tested? | `.venv/bin/python -m tests` runs them all: `tests/test_keyword_search.py` (TF-IDF vs scikit-learn), `tests/test_similarity.py` (hand-worked examples), `tests/test_semantic_search.py` (averaging vs the library), `tests/test_rerank.py` (re-ranking vs the library), `tests/test_hybrid.py` and `tests/test_metrics.py` (hand-worked examples) |

## License

The code, questions and labels are under the MIT license (`LICENSE`). The directive
texts in `data/text/` and `data/articles.jsonl` were extracted from public documents
issued by the National Bank of Ethiopia (nbe.gov.et; links to each PDF in
`data/sources.csv`), which remain theirs and carry no stated license.
