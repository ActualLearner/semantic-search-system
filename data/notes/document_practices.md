# Building the documents and the labels: practices from existing test collections

Short notes from reading how BEIR, MS MARCO, TREC and DPR build their collections, and how
datasets are documented. Each point says what we do with it here.

## 1. A passage is a short retrieval unit, cut by length or by structure

- **DPR** (Wikipedia for open-domain QA) splits each article "into multiple, disjoint text
  blocks of 100 words as passages, serving as our basic retrieval units", giving 21 million
  passages (Karpukhin et al. 2020, section 4.1): <https://arxiv.org/abs/2004.04906>
- **MS MARCO V2.1** (TREC 2024 RAG) uses "a sliding window size of 10 sentences and a stride
  of 5 sentences to create segments of text, roughly between 500-1000 characters":
  <https://trec-rag.github.io/annoucements/2024-corpus-finalization>
- **Here:** directives already have explicit structure, so we cut at the numbered sections
  (22.6, 2.10) instead of a fixed window. Most documents stay under 200 words, below
  MiniLM's 256-token reading window. A window would cut through the middle of a rule;
  a section is the unit a reader (and a question) refers to. Sections are not
  overlapping, so each word is in exactly one document. That keeps the labels simple:
  every answer is in a known set of documents.

## 2. Keep titles and headings as separate fields, not inside the text

- **BEIR** `corpus.jsonl` has `_id`, an optional `title` and `text` as separate fields:
  <https://github.com/beir-cellar/beir/wiki/Load-your-custom-dataset>
- **MS MARCO V2.1** segments keep `title` and `headings` (each subheading of the document)
  apart from the `segment` text: same link as above.
- **DPR** prepends the article title to each passage, but as a modelling choice ("Each
  passage is also prepended with the title of the Wikipedia article").
- **Here:** `directive_title`, `heading` (article) and `annex` are fields; `text` is only
  the section's own words. Prepending them is tested as a separate experiment (table 2).

## 3. Ids that are stable and show where the passage came from

- **MS MARCO V2.1** segment ids look like `msmarco_v2.1_doc_29_677149#3_1637632`: the parent
  document id, then `#3` for the segment number, and each segment records `start_char` /
  `end_char` in the parent (same link as above).
- **Here:** `FXD/01/2024:22.6` is the directive plus the number printed in it, so anyone can
  find the passage in the PDF. Ranges (`2.1-2.12`) cover grouped definitions. A long
  section with no deeper numbering is cut at list items into `1.6#1`, `1.6#2`, borrowing
  the `#` convention. Ids depend only on the source text, so rebuilding gives the same ids.

## 4. Use a standard file format: corpus, queries, qrels

- **BEIR:** `corpus.jsonl` (`_id`, `title`, `text`), `queries.jsonl` (`_id`, `text`), and a
  qrels `.tsv` with "three columns, i.e. the query-id, corpus-id and score in this order.
  Keep 1st row as header": <https://github.com/beir-cellar/beir/wiki/Load-your-custom-dataset>
- **TREC** qrels are `TOPIC ITERATION DOCUMENT# RELEVANCY`, ITERATION "almost always zero":
  <https://trec.nist.gov/data/qrels_eng/>
- **Here:** `data/articles.jsonl` maps directly to BEIR (`id` -> `_id`, `text` -> `text`,
  `title` = "directive: heading"). `src/export_beir.py` writes the corpus, queries and a
  BEIR qrels TSV to `data/beir/`, so any BEIR-compatible tool can score the collection.

## 5. Labels: judge every candidate, and know what pooling misses

- **TREC rules:** assessors "judge a document relevant if any piece of the document is
  relevant", and "Documents not occurring in the qrels file were not judged" and are
  "assumed irrelevant" (TREC qrels page above).
- **Pooling bias:** a pool built from a few systems favours documents those systems find.
  Buckley et al. (2007) show pools that are small relative to the collection favour
  documents containing the topic's title words:
  <https://link.springer.com/doi/10.1007/s10791-007-9032-x>. BEIR reports that many of its
  datasets have a lexical bias (candidates came from TF-IDF/BM25). On TREC-COVID, dense
  retrievers had 14-32% of their top-10 unjudged ("Hole@10"), against 3-6% for lexical
  ones. Judging those holes moved ANCE from below BM25 to 6.7 points above it (Thakur et
  al. 2021, "Impact of Annotation Selection Bias"): <https://arxiv.org/abs/2104.08663>
- **Here:** labelling without a pool from one system:
  - each question is labelled by reading every section of the directives it could touch,
    not just the top-k of TF-IDF or MiniLM;
  - a section counts as relevant if any part of it answers the question, so one question
    can have several relevant sections;
  - after a run, any top-3 document that was never judged is a hole. Pooling pass 2 judged
    every such hole of the table-2 systems before they were scored.
  - Questions are written first, from the directive titles only, and committed before labelling
    begins, so the labels can't shape the questions.

## 6. Ship a datasheet / dataset card with the data

- **Datasheets for Datasets** (Gebru et al., CACM 2021) propose that every dataset come
  with a datasheet covering its motivation, composition, collection process,
  preprocessing/cleaning/labelling, recommended uses, distribution and maintenance:
  <https://arxiv.org/abs/1803.09010>
- **Hugging Face dataset cards** are the dataset's `README.md`, with YAML metadata at the top
  (license, language, size, task) and prose sections. The docs recommend including
  "potential biases within the dataset": <https://huggingface.co/docs/hub/datasets-cards>
- **Here:** `data/DATASET.md` is the card for this collection. It covers:
  - the source: 8 NBE directive PDFs, with links in `data/sources.csv`;
  - how the text was split (the `src/corpus.py` docstring);
  - what was kept on purpose: OCR noise, boilerplate, blank forms;
  - known source quirks: numbering gaps such as FXD Annex Two having no 1.8, duplicates
    such as two article 9s in FIS/03/2020, and a heading truncated in the PDF;
  - how questions and labels were made, and the label counts.
