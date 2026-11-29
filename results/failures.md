# Failure analysis (table 1, before any improvement)

Data: 137 articles from 6 NBE directives, 24 labelled questions, top 3.

| System | Hit Rate@3 | MRR@3 | Misses |
|---|---|---|---|
| TF-IDF | 0.46 | 0.38 | 13 / 24 |
| MiniLM | 0.88 | 0.69 | 3 / 24 |

Every question's top 3 is in `per_query_table1.md`.

## The failure types, counted

| Failure type | What happens | TF-IDF | MiniLM |
|---|---|---|---|
| **Different words for the same thing** | The question and the article say it differently ("take out" vs "withdrawal", "school fees" vs "tuition / educational expenses", "lowest interest" vs "freely determined") | Most of its 13 misses (q08, q11, q12, q15, q18, q21) | Handles these: it misses none of them |
| **Boilerplate wins** | "Short Title", "Preamble", "Effective Date", "Repeal" and annex forms (35 of 137 articles, no rules in them) repeat the directive's name, so they match topic words but answer nothing | Ranked above the first correct article in **8 / 24** questions (13 of 72 top-3 slots) | **3 / 24** questions (11 of 72 slots) |
| **Answer past MiniLM's reading window** | MiniLM reads only the first 256 tokens of a text. 44 of 137 articles are longer, and 17 correct articles are too | Long articles also dilute TF-IDF: many unrelated words lower the score | q22 missed because of it |
| **Near-identical articles** | Large Exposures art. 4 and Related Party art. 4 use the same template sentence ("aggregate sum of all exposures ... shall not exceed X% of total capital") | | q11: the related-party article ranked above the large-exposure one |
| **Topic pull** | The strongest topic word in the question pulls in the general article on that topic, not the specific rule | q09 | q09 |

## Case 1. Different words: TF-IDF misses, MiniLM finds it
- **Question (q08):** "how much money can i take out of the bank in one day"
- **Expected:** FIS/03/2020:4 (the limit: Birr 200,000 per day for a person)
- **TF-IDF top 3:** SBB/96/2025:8, SBB/87/2024:7, SBB/88/2024:4 (scores 0.15 to 0.17, all unrelated)
- **MiniLM top 3:** FXD/01/2024:22, **FIS/03/2020:4**, SBB/88/2024:4 (hit at rank 2)
- **Why:** the article says "maximum cash withdrawal limit ... per day ... natural person". The question shares only common words with it ("money", "bank", "day"), and those appear everywhere. TF-IDF can only match words, so it lands on articles that happen to repeat "bank". MiniLM maps "take out of the bank" close to "cash withdrawal".
- **Possible fix:** semantic search already fixes it. Hybrid search keeps both strengths. Expanding the query with synonyms would help TF-IDF alone.

## Case 2. Boilerplate wins: a 14-word "Short Title" beats the answer
- **Question (q01):** "cash withdrawal limit for individuals"
- **Expected:** FIS/03/2020:4
- **TF-IDF top 3:** FIS/03/2020:8 (Penalty), FIS/03/2020:1 (**Short Title**), FIS/03/2020:5. Miss.
- **MiniLM top 3:** **FIS/03/2020:4**, FIS/03/2020:8, FIS/03/2020:5. Hit, but the three scores are close (0.67, 0.65, 0.60).
- **Why:**
  - Article 1 is 14 words: "This Directive may be cited as Cash Withdrawal Limit Directive No. FIS/03/2020". Nearly every word in it is a query word, so after length normalisation it scores high.
  - Article 4 holds the answer, but its 210 words dilute the match. It also says "natural person", never "individuals".
  - The same thing happens with "Short Title" in q02, q16, q17 and q20, and with "Preamble" in q10, q12 and q21.
- **Possible fix (shared code, helps both systems):**
  - drop the articles that contain no rules from the index; or
  - add the directive's title as a header to every article, so the directive's name no longer singles out the Short Title.

## Case 3. Answer past MiniLM's reading window: both miss
- **Question (q22):** "advance payment for imports"
- **Expected:** FXD/01/2024:A2.1 (Annex Two, rule 1.4.3 "Advance payment": up to USD 5,000 per supplier without a bank guarantee)
- **TF-IDF top 3:** FXD/01/2024:8, A3.13, A3.12. Miss.
- **MiniLM top 3:** FXD/01/2024:A6.3 ("Exports under Advance Payments", 38 words), A3.5, A3.1. Miss.
- **Why:**
  - A2.1 is 2,297 tokens long, and the advance-payment rule starts at **token 722**. MiniLM truncates at 256 tokens, so the article's vector only describes how import applications are registered. "Advance payment" is not in it at all.
  - The short A6.3 has almost exactly the query in its title, so it wins, even though it's about exports.
  - For TF-IDF, the rule's words are spread thin across 2,297 tokens.
- **Possible fix (shared code):** split long articles into their numbered sections and score each article by its best section. The rule would then sit in a section MiniLM can read.

## Case 4. Topic pull: both miss
- **Question (q09):** "my company exports coffee, how much of the dollars do we get to keep"
- **Expected:** FXD/01/2024:6 (rule 6.2: convert 50% to Birr, keep 50% in a retention account) or FXD/01/2024:15 (retention accounts)
- **TF-IDF top 3:** FXD/01/2024:7 (Export of Goods), A1.1 (export rules), A6.2 (dry-port exports). Miss.
- **MiniLM top 3:** FXD/01/2024:A6.2, FXD/01/2024:7, A3.14. Miss.
- **Why:**
  - This is not truncation: rule 6.2 starts at token 117, inside MiniLM's window.
  - The question's strongest topic is *exporting*, so both systems return the general export articles.
  - The answer's own words ("retention", "50 percent", "convert into Birr") never appear in the question, and "keep" is not "retain" for TF-IDF.
- **Possible fix:** a cross-encoder re-ranker, which reads question and article together, or headers that name each article's topic ("Repatriation and retention").

## Other notes
- **q05 "net open position limit" (both miss).** The limit article (SBB/96/2025:5) calls it "overall foreign exchange risk exposure ... +/-18% of Tier 1 capital". "Net open position" appears in the annex form and the sanctions article instead. The directive uses two names for one idea.
- **Ties.** Close scores near the top (q01 for MiniLM: 0.67 / 0.65 / 0.60) mean small changes can flip ranks. With 24 questions, one question moves Hit Rate by about 4 points.
- **Labels.** Every MiniLM "miss" was re-read by hand: none of its top-3 articles answered the question.
