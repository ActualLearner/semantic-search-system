# Query-writing practices

Practices from IR test-collection research, and how this collection uses them.

1. **Write questions without seeing the answer text.** If the writer has already read the passage, the question reuses its words and keyword search looks better than it is. Lee et al. (2019) found that "when the questioner already knows the answer, a traditional IR system such as BM25 is sufficient". On questions from people who were really looking for an answer, learned retrieval beat BM25 by up to 19 points exact match. ReQA reports more question/answer token overlap in SQuAD (written while reading the passage) than in Natural Questions (real search queries).
   - https://arxiv.org/abs/1906.00300
   - https://arxiv.org/abs/1907.04780
   - *Here:* the question writer reads only titles, never directive text.

2. **One need, many wordings.** UQV100 gave crowd workers 100 short "backstories" and got back 10,835 queries, or 5,764 unique wordings after normalisation. Real users phrase the same need in very different ways.
   - https://www.microsoft.com/en-us/research/publication/uqv100-a-test-collection-with-query-variability-2/
   - *Here:* exact/paraphrase pairs for the same need (e.g. n05/n06), casual lowercase phrasing, and typos left uncorrected.

3. **Binary relevance, with the "any part" rule.** TREC: "a document is judged relevant if any piece of it is relevant", "only binary judgments" are made, and the test is whether you would use the document if you were writing a report on the topic.
   - https://trec.nist.gov/data/reljudge_eng.html
   - *Here:* `data/GUIDELINES.md`, which uses a "would I point the user here?" test.

4. **Do not let one system choose what gets judged.** BEIR found that many of its datasets have a lexical bias: TF-IDF or BM25 picked the candidates for annotation. On TREC-COVID, 6.4% of BM25's top-10 hits were unjudged, against 14.4% for ANCE. Once those gaps were judged, ANCE's nDCG@10 rose from 0.654 to 0.735.
   - https://arxiv.org/abs/2104.08663
   - *Here:* labels were made by hand before any run. Two pooling passes then judged the systems' top results (TF-IDF and MiniLM, then the table-2 systems), and every label they added is logged.

5. **Unanswerable questions should be near misses.** SQuAD 2.0 wrote unanswerable questions "designed to look similar to answerable ones" and on the same topic. Off-topic ones would be easy to spot by word overlap alone.
   - https://arxiv.org/abs/1806.03822
   - *Here:* o06–o08 are real NBE topics next to the collection (MFI provisioning, insurance brokers, bank board composition) that none of the 8 directive titles cover.
