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
- **Labels.** 193 relevant (question, section) pairs, a median of 4 per question.
  - A section is relevant if it answers the question fully or in part (rules in
    `data/GUIDELINES.md`).
  - Labels were written by reading the directives before either system was run.
  - Then pooling pass 1 judged both systems' top 5 for every question (329 pairs). It
    added 4 labels and removed 3 (`data/notes/pooling_log.md`).
  - Before table 2 was scored, pass 2 judged every section the new systems put in their
    top 3 that nobody had judged (91 pairs). It added 1 label (section 6).

## 3. Systems

| | A: keyword | B: semantic |
|---|---|---|
| Code | `src/keyword_search.py` | `src/semantic_search.py` |
| Representation | TF-IDF vector over the collection's vocabulary | 384-dimensional embedding from `all-MiniLM-L6-v2` |
| Details | lowercase; words of 2+ characters; raw term count × smoothed idf; stored as {word: weight} | the library gives one vector per word piece; we average them; texts over 256 word pieces are cut |
| Score | cosine similarity, `src/similarity.py` | the same function |
| Index build (643 docs, CPU) | 0.1 s | about 21 s |
| Search time per question | about 11 ms | about 120 ms |

- Only the transformers come from a library (MiniLM here, and the reranker in section 6).
  TF-IDF, the averaging of MiniLM's word-piece vectors, cosine similarity, top-k, the
  metrics and everything in section 6 except the reranker model are plain Python, so each
  step can be shown. Tests check them against scikit-learn's `TfidfVectorizer`, against the library's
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


## 6. Improvement: give the sections their context back

The failure analysis chose the target: **lost context** is 6 of MiniLM's 9 misses and 7 of
TF-IDF's 19. Every directive section already stores its directive title and article
heading, but neither system searched them. Three ideas were tried. Each changes one thing
(`src/systems.py`), and all run on the same 40 questions and labels
(`python evaluate.py --table2`, full output in `results/table2.md`).

**Labels for the new systems.** The new systems put sections in their top 3 that nobody
had judged. Those would count as wrong by default, so before scoring, a second logged
pooling pass judged all 91 such pairs with the same rules. It added one label: q02 gets
FXD/01/2024:21.3, where exporters in Special Economic Zones keep 100% of their earnings.
None of the new pairs is in TF-IDF's or MiniLM's top 5, so table 1 is unchanged.

**Table 2.** "Fixed" means a miss for MiniLM that is now a hit; "broken" is the reverse.
The sign test gives the chance that a split this uneven is luck (`src/metrics.py`).

| System | Hit Rate@3 | MRR@3 | Fixed | Broken | Sign test p | Time per question |
|---|---|---|---|---|---|---|
| MiniLM (table 1, the baseline) | 0.78 | 0.70 | | | | 127 ms |
| Idea 1: MiniLM with headers | 0.75 | 0.71 | 3 | 4 | 1.00 | 128 ms |
| Idea 1: TF-IDF with headers | 0.50 | 0.43 | (vs TF-IDF: 1) | (vs TF-IDF: 2) | | 12 ms |
| The training's suggestion: hybrid (RRF) | 0.68 | 0.55 | 2 | 6 | 0.29 | 156 ms |
| Idea 2, control: MiniLM + reranker, section only | 0.72 | 0.67 | 1 | 3 | 0.62 | 1,480 ms |
| **Idea 2: MiniLM + reranker, with headers** | **0.82** | **0.73** | **4** | **2** | 0.69 | 1,599 ms |

(0.82 is 33 of 40 questions; MiniLM's 0.78 is 31 of 40.)

### 6.1 Idea 1: write the header into the text both systems index

`src/dataset.py: text_with_header` puts "directive title > article heading" in front of
each section, for example "SBB/87/2024 LARGE EXPOSURES > Exposure Limits".

- **MiniLM: no gain.** It fixed 3 lost-context questions (q03, q05, q16) but broke 4
  others (q09, q18, n08, n13): 30 of 40 instead of 31.
- **Why it broke them:** MiniLM averages all the word pieces into one vector. The header is
  the same for every section of an article, so it pulls all the sibling sections toward the
  same point, and in a short section the header outweighs the section's own words.
  - n13 "which exposures are exempt from the large exposure limit" was a hit. With
    headers, every Large Exposures section now matches "large exposure", and the
    exemptions (headed "Exclusions") drop out of the top 3.
  - n08 "can one agent work for more than one insurer": two 40-word cross-reference
    sections under the heading "Insurance Agents and Insurance Brokers" jump to the top.
- **TF-IDF: no gain** either (20 of 40 instead of 21). It fixed q05, whose words ("open
  position ... limit") are in its article heading, and broke q16 and o05. The header adds
  the same words to many sections at once, so it helps find the right article but not
  the right section in it: for o05 ("requirements to become an insurance agent"), the
  sections headed "Insurance Agents and Insurance Brokers" took the top places.

### 6.2 The training's suggestion: hybrid search (RRF)

`src/hybrid.py` merges the TF-IDF and MiniLM rankings with reciprocal rank fusion:
score = 1/(60 + rank in TF-IDF) + 1/(60 + rank in MiniLM).

- **It made MiniLM worse: 27 of 40.** It fixed 2 questions and broke 6.
- **Why:** RRF gives both rankings an equal vote, and TF-IDF is wrong on 19 of the 40
  questions. Hybrid search helps when two systems are both good and fail on different
  questions, as in the training's "JWT" example. Here MiniLM already fixes 12 of TF-IDF's
  misses, TF-IDF fixes only 2 of MiniLM's, and none of MiniLM's misses comes from an ID
  or a rare exact term.

### 6.3 Idea 2: retrieve with MiniLM, then re-rank with a cross-encoder that reads the header

**Why re-ranking.** MiniLM usually finds the answer but ranks it too low: its top 20 holds
a correct section for 39 of the 40 questions, and its top 3 for only 31. A **cross-encoder**
(`cross-encoder/ms-marco-MiniLM-L6-v2`) reads the question and one section together, as one
text, and outputs a relevance score. It's too slow to read all 643 sections (one
transformer run per pair), so it re-orders MiniLM's top 20 (`src/rerank.py`). This is the
"retrieve, then re-rank" pattern in the sentence-transformers documentation.

**Why it may succeed where idea 1 failed.** The reranker reads the header *together with*
the question, instead of averaging it into a stored vector. It can use the header to
check the topic and still use the section's own words to tell siblings apart.
MiniLM's shortlist is still built from the plain sections, where it does best.

**Result: 33 of 40 (0.82), MRR 0.73.**
- **It fixed 4 questions, and all 4 are lost-context misses from section 5:** q03, q11,
  q16, n12. For example, q03 "large exposure limit of a bank" now gets SBB/87/2024:4.1,
  the 25% limit, at rank 1.
- **The control shows the header is what helps.** The same reranker on the same
  shortlist, reading the section only, fixed 1 and broke 3 (29 of 40). Adding the header,
  with nothing else changed, fixed 4 more questions (q03, q11, q18, n12) and broke none.
- It also gets back 3 of the 4 questions that headers broke inside MiniLM (q18, n08, n13).
- **By question type:** exact 0.83 → 0.92 and technical 0.79 → 0.93, but **paraphrase
  0.71 → 0.64** (MRR 0.57 → 0.43).
- **It broke 2 questions, both paraphrases:** q09 ("how much of the dollars do we get to
  keep") and n06 (with the typo "insurence"). The reranker was trained on MS MARCO, web
  search questions paired with the passages that answer them, and it reads literally.
  Its own scores show this: **on 8 questions, even its best candidate scores below −4**
  (it judges nothing in the shortlist relevant), and **all 8 are paraphrases**.
- **Shortlist size:** with the top 10 or the top 30 instead of the top 20, it gets 33 and
  32 of 40, and at every size the version reading the header beats the one without
  (`results/table2_depth10.md`, `results/table2_depth30.md`; `python evaluate.py --table2
  --depth 10`). So the result doesn't hinge on that choice.

**Is it real?** The gain is small: 4 fixed against 2 broken, sign test p = 0.69, so the
*size* of the gain could be luck. The evidence that the mechanism is real is *which*
questions moved: exactly the failure type it targeted, and the header-only control (4
fixed, 0 broken, p = 0.12). Proving the size would need more questions.

**Trade-offs.**
- **Speed:** about 12× slower on CPU, 127 ms → 1,599 ms per question, because the reranker
  runs the transformer 20 more times per question.
- **One more model** (about 90 MB, same library, nothing new to install).
- **Worse on everyday wording** (paraphrases), as above.
- **Still no "not covered" answer.** That needs its own work (section 5).

### 6.4 Verdict

**Kept: MiniLM, then the cross-encoder re-reading the top 20 with their headers.** It fixes
the main failure without blurring sibling sections. The lesson is that **where** the
context goes matters as much as adding it. The same header hurt when it was averaged into
MiniLM's vector and helped when the reranker read it next to the question. It is the right
setup when a 1.5-second answer is acceptable and questions use the directives' own terms.
For casual questions MiniLM alone is better.

## 7. Conclusions

- **Semantic search beats keyword search on this domain**, 31 vs 21 of 40 questions, on
  every question type. It isn't luck: MiniLM fixed 12 of TF-IDF's misses and broke 2
  (p = 0.013).
- **In regulations, keyword search loses even on "exact" questions,** because the exact
  terms live in titles and headings more than in the section text.
- **The main remaining failure is lost context,** and fixing it depends on where the
  context goes. Averaged into the embedding, the header blurred sibling sections (no
  gain). Read next to the question by a re-ranker, it fixed the targeted questions (31 →
  33 of 40).
- **Hybrid search isn't automatically an improvement.** It needs two comparably good
  systems that fail on different questions. Here it cost 4 questions.
- **40 questions are enough to show a large difference** (MiniLM vs TF-IDF) **but not a
  small one** (the re-ranker's +2). Counting which questions moved, and why, said more
  than the averages.
- **Still open:** saying "not covered" (no single score cutoff works, section 5), and the
  re-ranker's weakness on everyday wording.
- **Next steps, in order:**
  1. Fine-tune MiniLM on synthetic (question, section) pairs written from the sections,
     with sibling sections as hard negatives, never on the 40 test questions.
  2. Compare a bi-encoder trained on question–passage pairs (`multi-qa-MiniLM-L6-cos-v1`).
  3. BM25 instead of TF-IDF.
  4. More questions, so a gain of 2–3 questions can be tested properly.
