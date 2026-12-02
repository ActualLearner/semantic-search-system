# Keyword and Semantic Search over Ethiopian Banking Directives

Abdellah Shafi, iCog Labs AI internship, December 2026

## Abstract

This report compares a TF-IDF keyword search with a sentence-embedding semantic search
(all-MiniLM-L6-v2) on 643 sections of eight National Bank of Ethiopia directives, using
40 questions written before the directives were read. Semantic search places a correct
section in its top three for 31 of the 40 questions (Hit Rate@3 0.78, MRR@3 0.70),
against 21 for TF-IDF (0.53, 0.47). A paired sign test puts this difference beyond chance
(p = 0.013). The main remaining failure is lost context: a section is searched without
the directive title and article heading that carry the words of the question. Writing the
header into the indexed text did not help, and hybrid search with reciprocal rank fusion
made results worse. Re-ranking MiniLM's top 20 with a cross-encoder that reads each
section together with its header raised Hit Rate@3 to 0.82 (33 of 40) and MRR@3 to 0.73.
It fixed four lost-context questions and broke two paraphrased ones, at about twelve
times the search time. On 40 questions this gain is too small to be confirmed
statistically.

## 1. Task

The task is to build two search systems over one collection of short documents: (A) TF-IDF
vectors compared with cosine similarity, and (B) embeddings from a pretrained
sentence-transformers model, also compared with cosine similarity. Both are evaluated on
labelled questions with Hit Rate@3 and MRR@3. Their failures are then analysed, and one
improvement is chosen, implemented and evaluated on the same questions and labels.

The domain chosen is Ethiopian banking regulation. People ask about these rules in
everyday words ("how much money can I take out of the bank in one day"), while the
directives use regulatory language ("maximum cash withdrawal limit ... for a natural
person"). This gap between the words of the question and the words of the answer is the
problem semantic search is meant to solve.

## 2. Dataset

Documents. Eight directives were taken from the National Bank of Ethiopia website (links in
`data/sources.csv`): foreign exchange, interest rates, cash withdrawal limits, large
exposures, related-party transactions, banks' foreign exchange exposure, asset
classification and provisioning, and microinsurance agents. Their text was extracted from
the PDFs and split at each directive's own numbering, so that one document is one
numbered section: 643 documents, median length 66 words, maximum 267. Short documents mean
that a correct result points to one specific rule. The text is used as extracted,
including the OCR errors of one scanned directive. Preambles, short titles, effective
dates and blank forms (61 documents, 9%) are kept, as a real index would keep them.

Questions. There are 40 labelled questions of three types, as the task requires: 12 use
the directives' own terms (exact), 14 use everyday wording (paraphrase), and 14 use jargon
or wording that fits several directives (technical or ambiguous). They were written from
the directive titles only, without reading the sections, and committed to version control
before labelling began, because questions written after reading the text tend to copy its
words, which favours keyword search. Seven further questions are answered by no directive. They are
kept apart and not scored.

Labels. A section is relevant to a question if it answers it fully or in part (rules in
`data/GUIDELINES.md`). The labels were first written by reading the directives, before
any system was run. They were then completed by pooling, the standard practice of judging
the top results of the systems being compared: a first pass judged the top 5 of both
systems (329 pairs, 4 labels added, 3 removed as errors), and a second pass judged the top
3 of the systems in section 6 (91 pairs, 1 label added). The result is 193 relevant
(question, section) pairs, a median of 4 per question. Every judgement is recorded with a
reason in `data/notes/pooling_log.md`, and a dataset card is in `data/DATASET.md`.

## 3. Systems

System A, TF-IDF. Text is lowercased and split into words of two or more characters. A
word's weight in a section is its count in the section (TF) multiplied by its inverse
document frequency, IDF = ln((1 + N) / (1 + n)) + 1, where N = 643 is the number of
sections and n the number that contain the word. Rare words therefore count more than
common ones. Each section is a sparse vector of these weights.

System B, MiniLM. The pretrained model all-MiniLM-L6-v2 splits a text into word pieces
(at most 256), passes them through six transformer layers, and returns one 384-number
vector per word piece. These are averaged into one vector per text (mean pooling). The
same model encodes the sections, once, and each question.

Both systems score a question against every section with the same cosine similarity,
cos(a, b) = a·b / (|a| |b|), and return the three highest. Only the transformer models
come from a library. TF-IDF, the averaging, cosine similarity, ranking, the metrics and
all of section 6 except the models are written in plain Python. Tests check them against
scikit-learn's TfidfVectorizer, against the library's own averaging and ranking, and
against examples worked out by hand. On a CPU, building the index takes 0.1 s for TF-IDF
and about 21 s for MiniLM, and a search takes about 11 ms and 120 ms respectively.

## 4. Results

Hit Rate@3 is the share of questions with at least one correct section in the top three.
MRR@3 is the mean, over questions, of 1/r, where r is the rank of the first correct
section (1, 1/2 or 1/3, and 0 if none is in the top three). With 40 questions, one
question changes Hit Rate@3 by 0.025.

To judge whether a difference between two systems is real, the questions that one system
gets right and the other gets wrong are counted. If the systems were equally good, each of
these questions would be equally likely to favour either one. The exact two-sided sign
test (McNemar's test for paired data) gives the probability of a split at least as uneven
as the one observed.

Table 1. Baseline results (Hit Rate@3 / MRR@3), 40 questions.

| System | All | Exact (12) | Paraphrase (14) | Technical (14) |
|---|---|---|---|---|
| TF-IDF | 0.53 / 0.47 | 0.67 / 0.62 | 0.29 / 0.24 | 0.64 / 0.57 |
| MiniLM | 0.78 / 0.70 | 0.83 / 0.83 | 0.71 / 0.57 | 0.79 / 0.70 |

MiniLM is better on every question type. It answers 12 questions that TF-IDF misses and
misses 2 that TF-IDF answers (sign test p = 0.013), so the difference is unlikely to be
chance. The largest gap is on paraphrases: TF-IDF needs shared words, and "take out" never
matches "withdrawal". TF-IDF also loses on exact questions, because in these directives
the exact terms ("large exposure", "net open position") are mostly in the article heading
or the directive title, which neither system searches, rather than in the section text.
Differences within one question type (12 to 14 questions) are only indicative.

## 5. Failure analysis

Every miss was read and assigned one main cause. Four cases are written up in full in
`results/failures.md`.

Causes of the baseline misses (number of questions).

| Cause | TF-IDF | MiniLM |
|---|---|---|
| Lost context: the question's words are only in the heading or directive title | 7 | 6 |
| Different words for the same thing | 9 | 0 |
| The answer depends on a definition elsewhere | (counted above) | 3 |
| A short section repeats the question's words | 2 | 0 |
| A neighbouring section ranks above the answer | 1 | 0 |
| Total | 19 | 9 |

Lost context is the main failure of both systems. For example, the question "large
exposure limit of a bank" is answered by section 4.1 of the Large Exposures directive:
"The aggregate sum of all exposures ... shall at no time exceed twenty five percent (25%)
of the total capital of the bank". The section never says "large exposure"; those words
are only in the directive's title. Its near-copy in the related-party directive, with
"related party" in place of "counterparty", is ranked above it. TF-IDF's specific weakness
is vocabulary. MiniLM's is context, which neither system can recover from text it does not
index.

The systems also cannot say that a question is not covered. Both always return three
sections, and the scores do not separate the seven unanswerable questions from real ones:
MiniLM's best score on one unanswerable question (0.63) is at least as high as its best
score on 25 of the 40 answerable questions, so no single score threshold can tell them
apart.

## 6. Improvement

The failure analysis sets the target: lost context, 6 of MiniLM's 9 misses. Every section
already carries its directive title and article heading. Two ways of using them were
tested, together with hybrid search, the common remedy when two systems fail in opposite
ways. Each variant changes one thing from the baseline, and all are run on the same 40
questions and labels. "Fixed" counts questions MiniLM misses that the variant answers,
"broken" the reverse.

Table 2. Improvement experiments, compared with MiniLM.

| System | Hit Rate@3 | MRR@3 | Fixed | Broken | Sign test p | Time per question |
|---|---|---|---|---|---|---|
| MiniLM (baseline) | 0.78 | 0.70 | | | | 127 ms |
| MiniLM, header in the indexed text | 0.75 | 0.71 | 3 | 4 | 1.00 | 128 ms |
| TF-IDF, header in the indexed text | 0.50 | 0.43 | | | | 12 ms |
| Hybrid, TF-IDF + MiniLM (RRF) | 0.68 | 0.55 | 2 | 6 | 0.29 | 156 ms |
| MiniLM + re-ranker, section only | 0.72 | 0.67 | 1 | 3 | 0.62 | 1,480 ms |
| MiniLM + re-ranker, section with header | 0.82 | 0.73 | 4 | 2 | 0.69 | 1,599 ms |

### 6.1 Header in the indexed text

Each section was prefixed with "directive title > article heading" (for example "SBB/87/2024
LARGE EXPOSURES > Exposure Limits") before indexing. For MiniLM this fixed three
lost-context questions but broke four others, leaving 30 of 40 correct instead of 31.
MiniLM averages all word pieces into one vector, and the header is identical for every
section of an article, so it pulls sibling sections towards the same point; in a short
section it outweighs the section's own words. The question "which exposures are exempt from
the large exposure limit" was answered before, but with headers every Large Exposures
section matches "large exposure", and the exemptions dropped out of the top three. TF-IDF
did not gain either (20 of 40 instead of 21; one question fixed, two broken), for the same
reason: the header adds the same words to many sections at once, which helps to find the
right article but not the right section within it.

### 6.2 Hybrid search

Reciprocal rank fusion (RRF) merges two rankings by giving each section the score
1/(60 + rank in TF-IDF) + 1/(60 + rank in MiniLM). It uses ranks rather than scores
because the two systems' scores are on different scales. It lowered the result to 27 of
40, fixing two questions and breaking six. RRF gives both rankings an equal vote, and
TF-IDF is wrong on 19 of the 40 questions. Fusion helps when two systems are comparably
good and fail on different questions, for example when one handles rare identifiers.
Here MiniLM already answers 12 of TF-IDF's misses, TF-IDF answers only 2 of MiniLM's, and
none of MiniLM's misses is caused by an identifier or a rare exact term.

### 6.3 Re-ranking with the header

MiniLM usually finds a correct section but ranks it too low: a correct section is in its
top 20 for 39 of the 40 questions, but in its top 3 for only 31. A cross-encoder
(cross-encoder/ms-marco-MiniLM-L6-v2) reads the question and one section together, as one
text, and outputs a relevance score. It is more precise than comparing two separately
computed vectors, but it needs one transformer run per (question, section) pair, so it
only re-orders MiniLM's top 20. This retrieve-then-re-rank design follows Nogueira and Cho
(2019) and the sentence-transformers documentation. The re-ranker reads each section with
its header. Unlike in 6.1, the header is not averaged into a stored vector but read next
to the question, so it can confirm the topic while the section's own words still separate
siblings. MiniLM's shortlist is still built from the plain sections, where it performs
best.

This raised the result to 33 of 40 (0.82) and MRR@3 to 0.73. All four questions it fixed
are lost-context misses from section 5; for example, "large exposure limit of a bank" now
returns the 25% limit first. A control isolates the header's effect: the same re-ranker on
the same shortlist, reading the section only, reaches 29 of 40, and adding the header with
nothing else changed fixes four more questions and breaks none (p = 0.12). It also
recovers three of the four questions that the header broke inside MiniLM. With shortlists
of 10 and 30 instead of 20 it reaches 33 and 32 of 40, and the version reading the header
is better at every size.

By question type, exact questions rose from 0.83 to 0.92 and technical questions from 0.79
to 0.93, but paraphrases fell from 0.71 to 0.64 (MRR@3 0.57 to 0.43). The two questions
it broke are both paraphrases, one with a spelling error ("insurence"). The re-ranker was
trained on MS MARCO, web search questions paired with the passages that answer them
(Bajaj et al., 2016), and it matches wording more literally. Its own scores show this: on
8 questions its best candidate scores below -4, meaning it judges nothing in the shortlist
relevant, and all 8 are paraphrases.

The gain is small. Four questions fixed against two broken gives p = 0.69, so the size of
the improvement could be chance. The evidence that the mechanism is real is which
questions changed: exactly the failure type that was targeted, together with the
header-only control. The costs are a search time about twelve times longer on a CPU (127
ms to 1,599 ms per question), a second model of about 90 MB, and weaker results on everyday
wording. It does not address unanswerable questions.

The re-ranker reading the header is kept as the improvement. The main finding is that
where the context is placed matters as much as adding it: the same header made results
worse when averaged into MiniLM's vector and better when read next to the question by the
re-ranker.

## 7. Conclusions

Semantic search clearly outperforms keyword search on this collection, on every question
type, and the difference is unlikely to be chance (31 against 21 of 40 questions,
p = 0.013). In regulatory text keyword search loses even on questions that use the exact
terms, because those terms sit in titles and headings more than in the sections
themselves.

The main remaining failure is lost context, and fixing it depends on where the context
goes. Averaged into the embedding, the header blurred sibling sections; read next to the
question by a re-ranker, it fixed the targeted questions (31 to 33 of 40) at a cost in
speed and in robustness to everyday wording. Hybrid search is not an improvement by
default: it requires two comparably good systems that fail on different questions, and
here it cost four questions.

Forty questions were enough to establish a large difference (MiniLM against TF-IDF) but not
a small one (the re-ranker's two questions). Counting which questions changed, and why,
was more informative than the averages.

Limitations. All labels come from one annotator, so there is no agreement figure. The
pools were drawn from the systems being compared, at depths 5 and 3. One directive
contains OCR errors, and later amendments to the foreign exchange directive are not
included. No system can yet answer that a question is not covered.

Future work, in order: fine-tune MiniLM on synthetic (question, section) pairs written from
the sections, with sibling sections as hard negatives and never using the 40 test
questions; compare a bi-encoder trained on question and passage pairs
(multi-qa-MiniLM-L6-cos-v1); replace TF-IDF with BM25; and write more questions, so that a
difference of two or three questions can be tested properly.

## Reproducibility

All results are produced by the code in this repository (see README.md):
`python evaluate.py` writes Table 1 (`results/table1.md`), `python evaluate.py --table2`
writes Table 2 (`results/table2.md`; `--depth 10` and `--depth 30` give the other
shortlist sizes), and `python evaluate.py --shortlist` gives the share of questions with a
correct section in MiniLM's top N. The output for every question and system is in
`results/per_query_table1.md` and `results/per_query_table2.md`. No step is random, so the
same commands give the same scores; only the timings vary between runs.

## References

Bajaj, P., Campos, D., Craswell, N., et al. (2016). MS MARCO: A human generated machine
reading comprehension dataset. arXiv:1611.09268.

Cormack, G. V., Clarke, C. L. A., and Buettcher, S. (2009). Reciprocal rank fusion
outperforms Condorcet and individual rank learning methods. Proceedings of SIGIR 2009.

Manning, C. D., Raghavan, P., and Schütze, H. (2008). Introduction to Information
Retrieval. Cambridge University Press. Chapters 6 (term weighting) and 8 (evaluation).

McNemar, Q. (1947). Note on the sampling error of the difference between correlated
proportions or percentages. Psychometrika, 12(2), 153-157.

National Bank of Ethiopia. Directives FXD/01/2024, NBE/INT/13/2026, FIS/03/2020,
SBB/87/2024, SBB/88/2024, SBB/90/2024, SBB/96/2025 and SMIB/4/2026. https://nbe.gov.et
(file links in `data/sources.csv`).

Nogueira, R., and Cho, K. (2019). Passage re-ranking with BERT. arXiv:1901.04085.

Reimers, N., and Gurevych, I. (2019). Sentence-BERT: Sentence embeddings using Siamese
BERT-networks. Proceedings of EMNLP-IJCNLP 2019.

Thakur, N., Reimers, N., Rücklé, A., Srivastava, A., and Gurevych, I. (2021). BEIR: A
heterogeneous benchmark for zero-shot evaluation of information retrieval models.
NeurIPS 2021 Datasets and Benchmarks Track.

Wang, W., Wei, F., Dong, L., Bao, H., Yang, N., and Zhou, M. (2020). MiniLM: Deep
self-attention distillation for task-agnostic compression of pre-trained transformers.
NeurIPS 2020.
