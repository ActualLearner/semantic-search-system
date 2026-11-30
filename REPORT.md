# Keyword vs semantic search on NBE directives

## 1. Task

- Build two search systems over one collection of short documents:
  - **A**, TF-IDF with cosine similarity;
  - **B**, sentence-transformers embeddings with cosine similarity.
- Compare them on labelled questions with Hit Rate@3 and MRR@3.
- Analyse where they fail, then make one improvement and measure it on the same
  questions and labels.

## 2. Dataset

The full dataset card is `data/DATASET.md`.

- **Domain.** National Bank of Ethiopia directives, chosen because people ask about them
  in everyday words that the regulatory text doesn't use.
- **Documents.** 643 documents, built from 8 directive PDFs: foreign exchange, interest
  rates, cash withdrawal limits, large exposures, related-party transactions, banks' FX
  exposure, asset classification and provisioning, and microinsurance agents.
  - Each document is one numbered section (median 66 words, max 267). Splitting at the
    directive's own numbering keeps documents short, and a hit points to one rule.
  - The text is used as extracted, OCR noise included.
  - Preambles, short titles, effective dates and blank forms (61 documents, 9%) are kept,
    as a real index would keep them.
- **Questions.** 40 labelled questions: 12 exact keyword, 14 paraphrase, 14
  technical/ambiguous.
  - They were written blind, from the directive titles only, and committed to git before
    any labelling. Questions written after reading the text copy its words and flatter
    keyword search.
  - 7 more questions have no answer in any directive. They are kept out of the scores.
- **Labels.** 192 relevant (question, section) pairs, a median of 4 per question.
  - A section is relevant if it answers the question fully or in part (rules in
    `data/GUIDELINES.md`).
  - Labels were written by reading the directives before either system was run.
  - Then one pooling pass judged both systems' top 5 for every question (329 pairs). It
    added 4 labels and removed 3 (`data/notes/pooling_log.md`).

## 3. Systems

| | A: keyword | B: semantic |
|---|---|---|
| Code | `src/keyword_search.py` | `src/semantic_search.py` |
| Representation | TF-IDF vector over the collection's vocabulary | 384-dimensional embedding from `all-MiniLM-L6-v2` |
| Details | lowercase; words of 2+ characters; raw term count × smoothed idf; stored as {word: weight} | the library gives one vector per word piece; we average them; texts over 256 word pieces are cut |
| Score | cosine similarity, `src/similarity.py` | the same function |
| Index build (643 docs, CPU) | 0.1 s | about 21 s |
| Search time per question | about 11 ms | about 120 ms |

- Only the transformer comes from a library. TF-IDF, the averaging of MiniLM's word-piece
  vectors, cosine similarity, top-k and the metrics are plain Python, so each step can be
  shown. Tests check them against scikit-learn's `TfidfVectorizer`, against the library's
  own averaging, and against examples worked out by hand.
- Plain Python is slower than numpy. Of MiniLM's ~120 ms per question, about 70 ms is our
  cosine loop over 643 sections (numpy did the same in about 0.1 ms) and about 25 ms is
  the transformer encoding the question. At this size speed doesn't matter, so the code
  favours being readable.
- Both systems index the same text, from `src/dataset.py: document_text`. Both pick the
  top 3 with the same function (`src/similarity.py`).

## 4. Results (table 1, before any improvement)

| System | Hit Rate@3 | MRR@3 |
|---|---|---|
| TF-IDF | 0.53 | 0.47 |
| MiniLM | 0.78 | 0.70 |

| Question type | Questions | TF-IDF | MiniLM |
|---|---|---|---|
| exact keyword | 12 | 0.67 / 0.62 | 0.83 / 0.83 |
| paraphrase | 14 | 0.29 / 0.24 | 0.71 / 0.57 |
| technical/ambiguous | 14 | 0.64 / 0.57 | 0.79 / 0.70 |

(Each cell is Hit Rate@3 / MRR@3. Per-question results: `results/per_query_table1.md`.)

- **MiniLM is better on every type.** TF-IDF misses 19 questions, MiniLM 9.
- **Paraphrases hurt TF-IDF most** (0.29). It needs shared words: "take out" never
  matches "withdrawal", and a typo ("insurence") matches nothing.
- **TF-IDF also loses on exact questions** (0.67 vs 0.83). The exact terms ("large
  exposure", "net open position") are often in the article heading or the directive
  title, not in the section text that is searched.
- **Small sample.** With 40 questions, one question is 2.5 points of Hit Rate. The
  differences inside a single type (12–14 questions) are only rough.

## 5. Failure analysis

Every miss was read by hand and given one main cause. The full write-up, with 4 cases,
is `results/failures.md`.

| Failure type | Example | TF-IDF misses | MiniLM misses |
|---|---|---|---|
| **Lost context:** the words the question uses are only in the section's heading or directive title | q03 "large exposure limit of a bank": the answer says "exposures ... shall not exceed 25% of total capital" | 7 | 6 |
| **Different words** | n06 "can i sell insurence for an insurance company" vs "microinsurance agent" | 9 | 0 |
| **Needs a definition** | n02 "3 months behind on my car loan" needs "more than ninety (90) days past due" | (in different words) | 3 |
| **Short sections repeating the question's words** | q01: a 20-word penalty section beats the withdrawal limit itself | 2 | 0 |
| **Ranking among close sections** | n05 | 1 | 0 |
| **Total misses** | | **19 of 40** | **9 of 40** |

- **Lost context is the main failure for both systems.** It is 6 of MiniLM's 9
  misses. It comes from the choice of short documents: a section such as "4.1 ... shall at
  no time exceed twenty five percent (25%) of the total capital" no longer carries the
  words "Large Exposures" from its title.
- **No "not covered" answer.** On the 7 unanswerable questions, both systems still return
  3 results. Their scores overlap with real answers: MiniLM scores 25 of the 40 answerable
  questions no higher than its best unanswerable one.
- **TF-IDF has a word problem; MiniLM has a context problem.** MiniLM fixes TF-IDF's
  different-words failures, but neither system can see context the indexed text doesn't
  contain.

## 6. Improvement

*To be decided from the failure analysis, then measured on the same 40 questions and
labels (table 2).*

## 7. Conclusions

*To be written after the improvement is measured.*
