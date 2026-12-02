---
pretty_name: NBE Directives Retrieval Test Collection
language:
- en
task_categories:
- text-retrieval
task_ids:
- document-retrieval
size_categories:
- n<1K
license: unknown
source_datasets:
- original
---

# NBE Directives Retrieval Test Collection

A small retrieval test collection (documents, questions and relevance labels, as in
BEIR or TREC) built from eight National Bank of Ethiopia (NBE) directives. It was made
to compare keyword search (TF-IDF) with semantic search (all-MiniLM-L6-v2) using Hit
Rate@3 and MRR@3, and to analyse their failures.

## Motivation

- People ask about NBE rules in everyday words ("how much money can i take out of the bank
  in one day"), but the directives use regulatory language ("maximum cash withdrawal limit
  ... natural person").
- The collection measures how well a search system bridges that gap.
- The documents are short numbered sections, so a hit points to the exact rule.

## Composition

**Documents:** 643 sections from 8 directives, 52,510 words in total. A median document
has 66 words, the mean is 82, and the maximum is 267. 640 of the 643 are 200 words or fewer.

| Directive | Topic | Documents | Boilerplate | Labels pointing here | Questions with a label here |
|---|---|---|---|---|---|
| FXD/01/2024 Foreign Exchange | Foreign exchange | 278 | 6 | 67 | 10 |
| NBE/INT/13/2026 Interest Rates (As Amended) | Interest rates | 26 | 8 | 10 | 3 |
| FIS/03/2020 Cash Withdrawal Limit | Transaction limits | 21 | 5 | 7 | 5 |
| SBB/87/2024 Large Exposures | Banking supervision | 38 | 5 | 22 | 6 |
| SBB/88/2024 Related Party Transaction | Banking supervision | 45 | 5 | 16 | 7 |
| SBB/96/2025 FX Exposure Limits of Banks | Banking supervision | 42 | 6 | 20 | 5 |
| SBB/90/2024 Asset Classification and Provisioning | Banking supervision | 108 | 14 | 16 | 4 |
| SMIB/4/2026 Licensing and Supervision of Microinsurance Agents | Microinsurance | 85 | 12 | 35 | 5 |
| **Total** | | **643** | **61 (9%)** | **193** | |

- **Boilerplate** means the preamble, the Short Title, Effective Date and Repeal sections, and
  blank report forms. These carry no rules but are kept, as in a real index. The
  `boilerplate` field marks them.
- **Questions:** 40 labelled questions and 7 out-of-scope questions (`data/out_of_scope.jsonl`).
  No section answers an out-of-scope question.

| Type | Meaning | Questions | Labels per question (min / median / max) |
|---|---|---|---|
| exact | uses the directive's own terms ("net open position limit") | 12 | 1 / 3.5 / 15 |
| paraphrase | everyday words ("my brother lives in the US, can he open a dollar account here") | 14 | 1 / 4.5 / 11 |
| technical | jargon or wording that fits several directives ("exposure limits") | 14 | 1 / 4.5 / 13 |
| **all** | | **40** | **1 / 4 / 15** (mean 4.8) |

- **Labels:** 193 relevant (question, section) pairs, covering 140 distinct sections.
  Three questions have relevant sections in more than one directive (q16, q19, n04).
- **Paired questions:** several questions come as an exact/paraphrase pair of the same
  need (q01/q08, q02/q09, q03/q11, q06/q12, q07/q14), and each pair's labels match, with
  two exceptions. q02 has one more section than q09, added in pooling pass 2 (see
  `data/notes/pooling_log.md`). And q14 ("my brother lives in the US...") asks whether a
  particular person qualifies, so it also has the definition of "non-resident Ethiopian".

## Collection process

1. **Source PDFs.** The 8 directives were published by NBE at nbe.gov.et. Links are in
   `data/sources.csv`.
2. **Text extraction.** Each PDF's text was extracted page by page into markdown, one file
   per directive in `data/text/`. FIS/03/2020 is a scanned PDF, so its text is OCR output,
   with letterhead noise and stray symbols.
3. **Section split.** `python -m src.corpus` builds `data/articles.jsonl`. Each numbered
   section (22.6, 4.1) is one document, and an article with no sections is one document. The
   module docstring documents every choice. In short:
   - definitions are grouped into chunks of up to 200 words;
   - a long section is split at its next numbering level, or cut at its list items (`#1`, `#2`);
   - annexes keep their own restarted numbering (`A2:1.4`);
   - blank forms and the preamble become one document per PDF page;
   - page markers, printed page numbers and markup are removed;
   - OCR noise is kept.
4. **Checks.**
   - Every source line ends up in exactly one document's text, except headings, which are
     kept in the `heading` and `annex` fields.
   - Ids are unique, and no document is empty.
   - 30 random documents were checked against the source.

Ids are `<directive>:<number as printed>`, e.g. `FXD/01/2024:22.6`. Document text does
not include the directive title or article heading; those are separate fields.

## Questions

- The questions were written by a separate person, working only from the directive titles,
  without reading any directive text, before any labelling.
- Typos and vague wording are kept on purpose ("insurence", "recieved").
- q01–q24 and o01–o05 were written for the first six directives. n01–n15 and o06–o08 were
  added when SBB/90/2024 and SMIB/4/2026 joined the collection.
- The labeller never edits question wording.
- o05 ("requirements to become an insurance agent") was written as out-of-scope. Labelling
  found it answered in part by the microinsurance agent rules in SMIB/4/2026, so it moved
  into the labelled set with `"moved_from": "out_of_scope"`.

## Labelling

- **Rule** (`data/GUIDELINES.md`): binary relevance at section level. A section gets 1 if it
  answers the question fully or in part, well enough that a user pointed to it would be
  satisfied. Being on the same topic is not enough.
- **Special cases:**
  - definitions count only when the question asks what a term means or who counts;
  - boilerplate counts only when asked for directly;
  - a pure cross-reference gets 0, and the section it points to is labelled instead;
  - a general penalty clause counts only if it names the question's case;
  - for a technical question, any reasonable reading counts.
- **Blind labels first:** every question was labelled by reading the candidate articles in
  full and searching all eight directives by hand with several wordings, before either
  search system was run. The result is in `data/notes/labels_before_pooling.jsonl`
  (191 labels).
- **Pooling pass 1** (`python -m src.pool`, log in `data/notes/pooling_log.md`):
  - Both systems were run on all 47 questions. Each system's top 5 unlabelled sections
    (329 pairs) were judged by reading them.
  - 4 were added and 325 rejected. 3 existing labels were removed as clear errors (n15:
    repayment-approval sections and a pure pointer).
  - The result after pass 1 is 192 labels.
  - No out-of-scope question had a relevant section in either system's top 5.
- **Pooling pass 2** (`python -m src.pool --table2`), before table 2 was scored:
  - The five new systems of table 2 were run on all 47 questions. Every section in their
    top 3 that pass 1 had not judged (91 pairs) was judged by reading it.
  - 1 was added (q02: FXD/01/2024:21.3, exporters in Special Economic Zones keep 100%),
    90 rejected. The result is 193 labels. Table 1 can't change: every new pair lies
    outside TF-IDF's and MiniLM's top 5.

## Files and format

| File | Content |
|---|---|
| `data/text/` | the extracted text of each PDF, one markdown file per directive, page by page |
| `data/articles.jsonl` | documents: `id`, `directive`, `directive_title`, `article`, `section`, `heading`, `annex`, `boilerplate`, `text` |
| `data/queries.jsonl` | labelled questions: `id`, `query`, `type`, `relevant` (section ids), optional `moved_from` |
| `data/out_of_scope.jsonl` | unanswerable questions: `id`, `query`, `relevant: []` |
| `data/beir/` | BEIR export (`python -m src.export_beir`) |

The BEIR export (https://github.com/beir-cellar/beir/wiki/Load-your-custom-dataset) has three files:

- **`corpus.jsonl`:** `_id`, `title`, `text`. `title` is the directive title and article
  heading, e.g. "FXD/01/2024 FOREIGN EXCHANGE: CASH LIMITS".
- **`queries.jsonl`:** `_id`, `text`. Only the 40 labelled questions are included.
- **`qrels/test.tsv`:** `query-id`, `corpus-id`, `score` (always 1), with a header row.

Tools that index title + text therefore see the headers, like the "with headers" systems
of this project's table 2. Table 1 indexes `text` only.

## Known limitations

- **One labeller.** The same person built the documents, wrote the labels and judged the
  pool, so there is no inter-annotator agreement figure. Borderline calls are explained in
  `data/notes/pooling_log.md`.
- **Small question set.** With 40 questions, one question moves Hit Rate by 2.5 points.
- **Shallow pool.** Pass 1 came from the two systems being compared, at depth 5, and
  pass 2 from the table-2 systems at depth 3. Sections that no system ranks highly were
  judged only in the blind pass.
- **OCR noise** in FIS/03/2020, and smaller extraction errors elsewhere. The directives'
  own numbering slips are kept as printed, for example FXD/01/2024 Annex Two has no 1.8.
- **Scanned directives excluded.** Directives that appear to be scanned page images were
  not used, for example FCP/01/2020 Financial Consumer Protection. So consumer questions
  such as fee complaints have no answer here (o03).
- **Amendments not included.** FXD/01/2024's later partial amendments (FXD/3/2025,
  FXD/04/2026, FXD/05/2026) are not included, so some FX labels may point to rules that
  have since changed.
- **Very short sections.** Some sections only make sense with their heading, for example
  "SBB/87/2024:5.3 Intraday interbank exposures." That is a known cost of section-level
  documents.
- **Partial answers count as relevant.** Under the binary "fully or in part" rule, some
  labels answer only part of a question:
  - n11 ("can bank employees get loans cheaper"): the arm's-length rule covers executives
    and directors, not all staff.
  - o05 ("requirements to become an insurance agent"): only microinsurance agents are covered.
- **One label seen near system output.** A demo search close to q13 was run before q13 was
  labelled. This is disclosed in the pooling log.

## License and attribution

- **Source texts:** the directives are public regulatory documents issued by the National
  Bank of Ethiopia. NBE states no license on them. Credit NBE and link the source PDFs:
  - [FXD/01/2024](https://nbe.gov.et/wp-content/uploads/2024/07/FXD012024-FOREIGN-EXCHANGE-1-1.pdf)
  - [NBE/INT/13/2026](https://nbe.gov.et/wp-content/uploads/2026/01/DIRECTIVE-NO.NBE-INT-13-2026-INTEREST-RATES-AS-AMENDED-.pdf)
  - [FIS/03/2020](https://nbe.gov.et/wp-content/uploads/2023/12/FIS-03-2020-Cash-Withdrawal-Limit.pdf)
  - [SBB/87/2024](https://nbe.gov.et/wp-content/uploads/2024/06/SBB872024LARGE-EXPOSURES-DIRECTIVE.pdf)
  - [SBB/88/2024](https://nbe.gov.et/wp-content/uploads/2024/06/SBB882024.-RELATED-PARTY-TRANSACTION.pdf)
  - [SBB/96/2025](https://nbe.gov.et/wp-content/uploads/2025/11/SBB962025-LICENSING-AND-SUPERVISION-OF-BANKING-BUSINESS-FOREIGN-EXCHANGE-EXPOSURE-LIMITS-OF-BANKS-DIRECTIVE-.pdf)
  - [SBB/90/2024](https://nbe.gov.et/wp-content/uploads/2024/06/SBB902024-ASSET-CLASSIFICATION-AND-PROVISIONING.pdf)
  - [SMIB/4/2026](https://nbe.gov.et/wp-content/uploads/2026/03/DIRECTIVE-NO.-SMIB-4-2026-LICENSING-AND-SUPERVISION-OF-MICROINSURANCE-AGENTS-.pdf)
- **Questions and labels:** no license has been chosen yet; the maintainer will decide.
