# Annotation guidelines

**Documents** are sections (articles) of NBE directives, with ids like `SBB/87/2024:4`. **Queries** are what a real user (a customer, bank or insurance staff, an exporter, a student) would type to find a rule. The question writer works from directive titles only. The labeller never rewrites a query: typos and vague wording are kept on purpose.

## Query types
- `exact`: uses the terms a regulation would use ("net open position limit").
- `paraphrase`: the same kind of need in everyday words ("how much money can i take out in one day").
- `technical`: jargon, or wording that could fit several directives ("exposure limits"). For an ambiguous query, label every section that answers **any reasonable reading** of it.

## Relevance rule (binary)
- **1**: the section answers the question, fully or in part, well enough that a user pointed to it would be satisfied.
- **0**: anything else, including sections that are only on the same topic.
- **Test:** "If this user asked me, would I point them to this section?"
- Judge each section on its own text, and check all directives, not only the one the query seems to target.

## Special sections
- **Definitions only:** 0, unless the query asks what a term means or who/what counts as something (e.g. q20 "who counts as a related party"). Then 1.
- **Boilerplate** (short title, scope boilerplate, effective date, repeal, blank report forms or annex templates): 0, unless the query asks about exactly that (e.g. "when does this take effect").
- **Cross-reference only** ("as provided in Article 5"): label the article it points to. The pointer section gets 1 only if it adds substance of its own, such as a number, a condition, an exception or a deadline.
- **General penalty or "compliance" sections:** 1 only if they cover the query's case specifically.

## Duplicates and near-duplicates
- **Same or nearly the same text in two places** (an amendment repeating the original, or two directives sharing a clause): label every copy 1. Do not pick one.
- **Paired queries** (an exact and a paraphrase of the same need, e.g. q01/q08) are intentional. Their labels should match unless the wording really changes the need. If they differ, write down why.
- **Two queries asking the same thing in near-identical words:** keep the earlier one and move the later one to `queries_dropped.jsonl` with a `dropped` reason (no question was dropped, so that file does not exist).

## Out-of-scope (unanswerable) questions
- A question is out-of-scope only if **no** section in the collection gets a 1. These go in `out_of_scope.jsonl` with `relevant: []`.
- Same topic is not enough. A bank-only rule does not answer a question about microfinance institutions.
- If labelling finds a section that partly answers an out-of-scope question, move the question into the query set with its labels and note the move.
- If a query has no relevant section, move it to out-of-scope. Do not force a weak match.

## Order of work
1. **Label first, blind to systems.** Read each query and search the corpus by hand. Use several wordings, including synonyms that are not in the query, so the labels are not biased toward keyword matches. Fix and commit the labels **before** seeing any TF-IDF or semantic-search output.
2. **A documented pooling pass for each set of systems.** After the labels are frozen (snapshot: `data/notes/labels_before_pooling.jsonl`), collect the top 5 sections from **both** systems for every query and judge any unjudged ones with the same rule. Log each change in `data/notes/pooling_log.md`: query id, section id, which system surfaced it, the new label, and a one-line reason. A label found to be clearly wrong may be corrected in the same log. No other changes after system output has been seen. When new systems are compared later (table 2), run the same pass on their top 3 before scoring them, judging only pairs no earlier pass has judged.
3. Drops (for any reason, including the article-length filter) go in `queries_dropped.jsonl` with the reason.
