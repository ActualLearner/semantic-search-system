# Keyword and Semantic Search over Ethiopian Banking Directives

Abdellah Shafi, iCog Labs AI internship, December 2026

## Abstract

This report compares TF-IDF keyword search with sentence-embedding semantic search
(all-MiniLM-L6-v2) on 643 sections of eight National Bank of Ethiopia directives, using
40 questions written from the directive titles alone. Semantic search finds a correct
section in its top three for 31 questions, against 21 for TF-IDF (Hit Rate@3 0.78 and
0.53), a difference unlikely to be chance (sign test p = 0.013). Its main remaining
failure is lost context: sections are searched without the title and heading that carry
the question's words. Adding the header to the indexed text did not help, and hybrid
search made results worse. Re-ranking MiniLM's top 20 with a cross-encoder that reads each
section together with its header raised Hit Rate@3 to 0.82 and MRR@3 to 0.73, at about
twelve times the search time. On 40 questions this gain is too small to be confirmed
statistically.

## 1. Task and domain

The task is to build a keyword search (TF-IDF vectors compared with cosine similarity) and
a semantic search (embeddings from a pretrained sentence-transformers model, also compared
with cosine similarity), evaluate both with Hit Rate@3 and MRR@3 on labelled questions,
analyse their failures, and evaluate one improvement on the same questions. The domain is
Ethiopian banking regulation, where people ask in everyday words ("how much money can I
take out of the bank in one day") about rules written in regulatory language ("maximum
cash withdrawal limit ... for a natural person").

## 2. Dataset

Eight National Bank of Ethiopia directives (foreign exchange, interest rates, cash
withdrawal limits, large exposures, related-party transactions, foreign exchange exposure,
loan classification and provisioning, and microinsurance agents) were extracted from
their PDFs and split at their own numbering, so that each document is one numbered
section: 643 documents, median length 66 words. OCR errors from one scanned directive and
boilerplate such as blank forms (61 documents) are kept, as a real index would keep them.

The 40 questions cover the three types the task requires: 12 use the directives' own terms
(exact), 14 use everyday wording (paraphrase) and 14 use jargon or wording that fits
several directives (technical). They were written from the directive titles only and
committed before labelling, because questions written after reading the text copy its
words and favour keyword search. Seven further questions have no answer in the collection
and are kept apart.

A section is relevant if it answers the question fully or in part. The labels were first
written by reading the directives, before any system was run, and then checked by
pooling: the systems' top results that nobody had judged were read and judged, in two
logged passes (329 and 91 pairs; 5 labels added, 3 removed as errors). The final set has
193 relevant pairs, a median of 4 per question.

## 3. Systems

TF-IDF weights each word of a section by its count in the section times
ln((1 + N) / (1 + n)) + 1, where N = 643 is the number of sections and n the number that
contain the word, so rare words count more. MiniLM splits a text into word pieces (at most
256), passes them through six transformer layers, and averages the resulting vectors into
one vector of 384 numbers. Both systems score every section with the same cosine
similarity, a·b / (|a| |b|), and return the three highest. Only the transformer models come
from a library. The rest is plain Python, checked by tests against scikit-learn, against
the library's own outputs and against hand-worked examples. A search takes about 11 ms with
TF-IDF and 120 ms with MiniLM on a CPU. Every table can be regenerated with the commands in
the README.

## 4. Results

Hit Rate@3 is the share of questions with a correct section in the top three. MRR@3 is the
mean of 1/r, where r is the rank of the first correct section (0 if none is in the top
three). To test whether a difference between two systems is real, the questions that only
one of them answers are counted. If there were no real difference, each such question would
favour either system with equal chance, and the exact sign test gives the probability of a
split at least as uneven as the one observed.

Table 1. Baseline results (Hit Rate@3 / MRR@3).

| System | All (40) | Exact (12) | Paraphrase (14) | Technical (14) |
|---|---|---|---|---|
| TF-IDF | 0.53 / 0.47 | 0.67 / 0.62 | 0.29 / 0.24 | 0.64 / 0.57 |
| MiniLM | 0.78 / 0.70 | 0.83 / 0.83 | 0.71 / 0.57 | 0.79 / 0.70 |

MiniLM is better on every question type. It answers 12 questions that TF-IDF misses and
misses 2 that TF-IDF answers (p = 0.013). The largest gap is on paraphrases, where TF-IDF
needs shared words ("take out" never matches "withdrawal"). TF-IDF also loses on exact
questions, because the exact terms ("large exposure", "net open position") are mostly in
titles and headings, which neither system searches.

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

Lost context is the main failure of both systems. The question "large exposure limit of a
bank" is answered by section 4.1 of the Large Exposures directive ("... shall at no time
exceed twenty five percent (25%) of the total capital of the bank"), which never says
"large exposure": those words are only in the directive's title. Neither system can say
that a question is not covered. MiniLM's best score on one unanswerable question (0.63) is
at least as high as its best score on 25 of the 40 answerable questions, so no single
score threshold can separate them.

## 6. Improvement

Lost context is the target, and every section already stores its directive title and
article heading. Two ways of using them were tested, together with hybrid search. Each
variant changes one thing and runs on the same questions and labels. "Fixed" and "broken"
count the questions that change from miss to hit, and from hit to miss, relative to MiniLM.

Table 2. Improvement experiments, compared with MiniLM.

| System | Hit Rate@3 | MRR@3 | Fixed | Broken | Sign test p | Time per question |
|---|---|---|---|---|---|---|
| MiniLM (baseline) | 0.78 | 0.70 | | | | 127 ms |
| MiniLM, header in the indexed text | 0.75 | 0.71 | 3 | 4 | 1.00 | 128 ms |
| TF-IDF, header in the indexed text | 0.50 | 0.43 | | | | 12 ms |
| Hybrid, TF-IDF + MiniLM (RRF) | 0.68 | 0.55 | 2 | 6 | 0.29 | 156 ms |
| MiniLM + re-ranker, section only | 0.72 | 0.67 | 1 | 3 | 0.62 | 1,480 ms |
| MiniLM + re-ranker, section with header | 0.82 | 0.73 | 4 | 2 | 0.69 | 1,599 ms |

*Header in the indexed text.* Prefixing each section with "directive title > article
heading" fixed three lost-context questions for MiniLM but broke four others. MiniLM
averages all word pieces into one vector, and the header is the same for every section of
an article, so sibling sections become harder to tell apart. For "which exposures are
exempt from the large exposure limit", every Large Exposures section now matched "large
exposure", and the exemptions fell out of the top three. TF-IDF did not gain either.

*Hybrid search.* Reciprocal rank fusion scores each section 1/(60 + rank in TF-IDF) +
1/(60 + rank in MiniLM). It lowered the result to 27 of 40, because it gives an equal vote
to TF-IDF, which is wrong on 19 of the 40 questions. Fusion helps when two comparably good
systems fail on different questions; here MiniLM already answers 12 of TF-IDF's misses.

*Re-ranking with the header.* A correct section is in MiniLM's top 20 for 39 of the 40
questions but in its top 3 for only 31, so the problem is ordering. A cross-encoder
(ms-marco-MiniLM-L6-v2) reads the question and one section together, as one text, and
outputs a relevance score. This needs one model run per pair, so it only re-orders
MiniLM's top 20, which is still built from the plain sections. Given each section with its
header, it reached 33 of 40 (Hit Rate@3 0.82, MRR@3 0.73), and the four questions it fixed
are all lost-context misses. A control isolates the header: the same re-ranker reading the
section alone reached 29 of 40, and adding the header with nothing else changed fixed four
more questions and broke none. Shortlists of 10 and 30 give 33 and 32 of 40. Exact and
technical questions improved (0.83 to 0.92 and 0.79 to 0.93), but paraphrases fell (0.71
to 0.64). The re-ranker was trained on web search questions and matches wording more
literally: both questions it broke are paraphrases, one of them misspelled.

The gain is small. Four questions fixed against two broken gives p = 0.69, so its size
could be chance. The evidence that the mechanism is real is which questions moved, together
with the control. The cost is a search about twelve times slower on a CPU (127 ms to
1,599 ms per question). The re-ranker reading the header is kept. The main finding is that
where the context is placed matters: the same header hurt when it was averaged into
MiniLM's vector and helped when the re-ranker read it next to the question.

## 7. Conclusions

Semantic search clearly outperforms keyword search on this collection (31 against 21 of 40
questions, p = 0.013), even on questions that use the exact terms, because in regulatory
text those terms sit in titles and headings. The main remaining failure is lost context. A
re-ranker that reads the header fixes the targeted questions (31 to 33 of 40) at a cost in
speed and in robustness to everyday wording, while hybrid search cost four questions here.
Forty questions were enough to establish a large difference but not a small one; counting
which questions changed, and why, said more than the averages.

The work is limited by a single annotator, pools drawn from the systems being compared,
OCR errors in one directive, and the lack of any "not covered" answer. Next steps are to
fine-tune MiniLM on synthetic question and section pairs, with sibling sections as hard
negatives; to test a bi-encoder trained on question and passage pairs; to replace TF-IDF
with BM25; and to write more questions.
