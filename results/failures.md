# Failure analysis (table 1, before any improvement)

Collection: 643 short documents (numbered sections of 8 NBE directives) and 40 labelled
questions, top 3. See `data/DATASET.md`.

| System | Hit Rate@3 | MRR@3 | Misses |
|---|---|---|---|
| TF-IDF | 0.53 | 0.47 | 19 / 40 |
| MiniLM | 0.78 | 0.70 | 9 / 40 |

Each question's top 3 is in `per_query_table1.md`. Every miss below was read by hand.

## Failure types (each miss counted once, by its main cause)

| Failure type | What happens | TF-IDF | MiniLM |
|---|---|---|---|
| **Lost context** | A section is searched without its article heading or directive title. Often the words the question uses (e.g. "large exposure", "open position", the fact that it's about FX accounts) live only in that heading or title. Splitting into sections made documents short, but cut them off from their context. | 7 (q03, q05, q11, q20, q22, n12, n14) | **6** (q03, q05, q11, q16, n12, n14) |
| **Different words** | The question and the section say it differently: "take out" vs "withdrawal", "school fees" vs "educational expenses", "sell insurence" vs "microinsurance agent" | **9** (q08, q09, q12, q13, q15, n02, n06, n09, n11) | 0 |
| **Needs a definition** | The answer depends on a definition elsewhere: a board member is a "related party", "3 months behind" is "more than ninety (90) days past due", a "bad loan" is "non-performing" | (counted above) | 3 (q10, n02, n11) |
| **Short sections that repeat the question's words** | A short section full of the question's words beats the one with the answer: "Penalty: ... violates the cash withdrawal limit" (20 words) beats the limit itself | 2 (q01, q24) | 0 |
| **Ranking among close sections** | The right directive and article, but a neighbouring section ranks above the answer | 1 (n05) | 0 |

**Automatic check of "lost context":** in 6 of TF-IDF's misses and 3 of MiniLM's, a word
from the question appears in the correct section's heading or directive title but not in
its text (q03, q05, q16, and for TF-IDF also q09, q12, q13, q20). The other cases above
were found by reading. There the question uses different words from the heading, so a
word check can't see them.

## Case 1. Lost context: both systems miss
- **Question (q03):** "large exposure limit of a bank"
- **Expected:** SBB/87/2024:4.1. The section reads: "The aggregate sum of all exposures
  ... held by a bank to a counterparty or a group of connected counterparties, shall at no
  time exceed twenty five percent (25%) of the total capital of the bank."
- **TF-IDF top 3:** SBB/96/2025:4.3 (FX exposure), SBB/87/2024:A1:p1 (blank report form),
  SBB/87/2024:5.1 (exclusions). Miss.
- **MiniLM top 3:** SBB/87/2024:9.1 (large-exposure policies), SBB/88/2024:4.2 (the
  related-party limit, which uses the same template sentence), SBB/87/2024:9.3. Miss.
- **Why:** the answer never says "large exposure" or "limit". Those words are only in its
  directive title ("Large Exposures") and its article heading ("Exposure Limits"), and
  both systems search only the section text. The related-party limit (SBB/88/2024:4.2)
  is the same sentence with "related party" in place of "counterparty", so without the
  title the two are almost indistinguishable.
- **Possible fix (shared code, helps both):** put "directive title › article heading"
  at the start of each section before indexing, so the section carries its context.

## Case 2. Different words: TF-IDF misses, MiniLM finds it
- **Question (n06):** "i have a small shop in my village, can i sell insurence for an
  insurance company"
- **Expected:** SMIB/4/2026 sections on licensing microinsurance agents (4.1, 4.3, 4.5…)
- **TF-IDF top 3:** FXD/01/2024:A3:7 (re-insurance premium payments), A1:1.6 (small export
  items), 15.2 (export retention). Miss.
- **MiniLM:** hit.
- **Why:**
  - TF-IDF needs shared words. "Insurence" is misspelled. "Insurance" matches the
    forex re-insurance rule. "Small" matches "small export items".
  - The licensing sections say "microinsurance agent" and "license", which aren't in the
    question.
  - MiniLM maps "sell insurance for an insurance company" close to "act as a
    microinsurance agent".
- **Possible fix:** semantic search already fixes it. Hybrid search keeps both strengths.

## Case 3. Needs a definition: both systems miss
- **Question (n02):** "im 3 months behind on my car loan, does the bank count it as a bad
  loan now"
- **Expected:** SBB/90/2024's definitions of "defaulted borrower" (2.11: more than ninety
  (90) days past due) and "non-performing exposures" (2.27), and the classification rules.
- **TF-IDF top 3:** FXD/01/2024:17.3, 17.6, 17.2. These are external-loan rules, matched
  on the word "loan". Miss.
- **MiniLM top 3:** SBB/90/2024:6.1.5 (the "Loss" category), 4.5 (loan review),
  NBE/INT/13/2026:4.9 (lending interest). Close, but miss.
- **Why:** the question needs two translations that neither model makes reliably: "3
  months" → "ninety (90) days", and "bad loan" → "non-performing". MiniLM gets the topic
  (loan classification) but not the specific definition.
- **Possible fix:** a cross-encoder re-ranker that reads the question and section together,
  or expanding the query with domain synonyms. Both are harder; this one stays open.

## Case 4. A short section that repeats the question's words: TF-IDF misses
- **Question (q01):** "cash withdrawal limit for individuals"
- **Expected:** FIS/03/2020:4.2 ("Birr 200,000 per day and Birr 1,000,000 per month for
  a natural person...")
- **TF-IDF top 3:** FIS/03/2020:8 (Penalty: "violates the cash withdrawal limit", 20
  words), 4.3, 1 (Short Title). Miss.
- **MiniLM:** hit at rank 1.
- **Why:** the penalty section is short and almost every word in it is a question word,
  so after length normalisation it scores higher. The answer says "natural person",
  never "individuals".
- **Possible fix:** a better length normalisation (as in BM25), or semantic search.

## Other notes
- **Cross-references.** n14 ("what happens if the NOP limit is breached"): the fine
  (SBB/96/2025:12.1) says "a bank that breaches Article 5", never "open position" or
  "NOP". This is context loss through a cross-reference.
- **Exact questions are not TF-IDF's strength here.** TF-IDF 0.67 vs MiniLM 0.83 on exact
  questions. The regulations use the "exact" terms in headings and titles more than in
  the section text.
- **Small numbers.** One question moves Hit Rate by 2.5 points.

## Questions no directive answers (not counted in Hit Rate or MRR)

Both systems always return 3 sections, even for the 7 questions in
`data/out_of_scope.jsonl`. Nothing tells the user "this isn't covered", and the scores
don't separate these questions from real ones:

| | TF-IDF top-1 score | MiniLM top-1 score |
|---|---|---|
| Unanswerable questions (7) | 0.15 to 0.23, median 0.21 | 0.39 to 0.63, median 0.54 |
| Answerable questions, hit (TF-IDF 21, MiniLM 31) | median 0.38 | median 0.61 |
| Answerable questions, miss (TF-IDF 19, MiniLM 9) | median 0.22 | median 0.50 |
| Answerable questions scoring no higher than the best unanswerable one | 14 of 40 | 25 of 40 |

- For example, MiniLM gives "how do i get licensed as an insurance broker" a score of
  0.63 on SMIB/4/2026:17.2, a microinsurance *agent* rule. That is higher than its top
  score on 25 of the 40 answerable questions.
- So with one fixed cutoff, MiniLM would either answer most of the unanswerable
  questions or refuse many answerable ones.

## What happened to the suggested fixes (table 2)

Case 1's fix, the header written into the indexed text, did not help MiniLM: it fixed 3
lost-context questions and broke 4, because the same heading averaged into every sibling
section blurs them together. The header did help when a cross-encoder re-ranker read it
next to the question: MiniLM's top 20, re-ordered that way, fixed 4 lost-context questions
(q03, q11, q16, n12) and broke 2 paraphrases (q09, n06). Hybrid search (Case 2's fix)
made MiniLM worse. Details: `results/table2.md` and `REPORT.md` section 6.
