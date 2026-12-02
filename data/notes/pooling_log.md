# Pooling log

Two pooling passes, both run after the labels were written by reading the directives:
- **Pass 1** (below): TF-IDF's and MiniLM's top 5, before table 1.
- **Pass 2** (at the end): the new systems of table 2, top 3, before table 2 was scored.

## How

- Blind labels: `data/notes/labels_before_pooling.jsonl` (40 questions, 191 labels, sha256 `ac002e1e598fc100...`), written before either system was run on any question.
- `python -m src.pool` ran TF-IDF and MiniLM on all 47 questions (40 labelled + 7 out-of-scope) and listed each system's top 5 sections that were not labelled (`data/notes/pool_candidates.md`, with full text).
- Each candidate was judged by reading it, with the rule in `data/GUIDELINES.md`: 1 if a user pointed to it would be satisfied, fully or in part; 0 if only on the same topic.
- Disclosure: while checking the corpus build (phase 1, before any labelling) one demo search was run: "how much birr can a traveller carry when leaving ethiopia". It is close to q13. Its output (FXD 22.6, FIS 4.2, FXD A5:2.2, FXD A4:9.2#2) was seen before q13 was labelled; q13 was still labelled by reading article 22 and Annexes Three and Four in full.

## Totals

| | Count |
|---|---|
| (question, section) pairs judged | 329 |
| found by TF-IDF only / MiniLM only / both | 158 / 131 / 40 |
| judged relevant, added | 4 |
| judged not relevant | 325 |
| existing labels removed (clear errors) | 3 |
| labels before -> after | 191 -> 192 |
| out-of-scope questions moved in by pooling | 0 |

Labels per question after pooling: min 1, median 4, max 15.

## Added

| Question | Section | Found by | Reason |
|---|---|---|---|
| q16 | SBB/87/2024:9.3 | TF-IDF #2 | Banks must set internal limits on exposures to large single or connected counterparties; an "exposure limits" reading (technical query, any reasonable reading). |
| q21 | NBE/INT/13/2026:4.6 | TF-IDF #1, MiniLM #4 | "Lending interest rates set by the Board of Directors of each bank" must follow written criteria: answers who sets them. |
| q21 | NBE/INT/13/2026:4.7 | MiniLM #2 | Rates set by each bank's board are submitted to NBE within 5 days: banks set them, NBE is told. |
| o05 | SMIB/4/2026:7.4 | MiniLM #3 | Mandatory 16-hour training per standardized product: a requirement to act as an agent, like 7.1/7.2 (labelled). |

## Removed

Asked to re-check the question with the most labels (n15, 18 labels) against the "a user would be satisfied" rule, three labels were on-topic but did not answer it:

| Question | Section | Reason |
|---|---|---|
| n15 | FXD/01/2024:17.6 | Approval of repayment of an already registered loan: same topic, but does not say how a loan or suppliers credit is approved. |
| n15 | FXD/01/2024:18.6 | Same as 17.6, for loans in kind. |
| n15 | FXD/01/2024:A2:1.10 | Pointer only ("on the basis of National Bank's directive governing external loans ... Article 17"); adds no condition of its own. |

The other 15 n15 labels each state an approval requirement: the NBE approval duty (17.1, 18.1), the approval requirements per type of borrower (17.2.x, 18.2.x), the approval letter and registration (17.3, 18.3), the all-in cost to disclose in the application (17.4, 18.4), the NBE letter for imports financed by an external loan (A2:1.5.5) and suppliers'-credit imports on NBE approval (A2:1.9).

## Known inconsistency

- Pass 2: FXD/01/2024:21.3-21.3.3 (SEZ exporters keep 100%) was added to q02 because a table-2 system surfaced it there. No system surfaced it for q09, q02's paraphrase pair, so q09 does not have it. Same rule as the 7.4 case below.
- SMIB/4/2026:7.4 (training per standardized product) was added to o05 because the pool surfaced it there. It was not surfaced for n05, so n05 does not have it. The guidelines allow no other changes after system output has been seen, so it was left as is.

## Every judgement

### q01: cash withdrawal limit for individuals

| Section | Found by | Label | Reason |
|---|---|---|---|
| FIS/03/2020:8 | TF-IDF #1, MiniLM #2 | 0 | Penalty for exceeding the limit; does not state the limit. |
| FIS/03/2020:4.3 | TF-IDF #2, MiniLM #5 | 0 | Bars withdrawals above "the limit in 4(2)"; a pointer with no amount of its own. |
| FIS/03/2020:1 | TF-IDF #3 | 0 | Short title (boilerplate). |
| FXD/01/2024:14.1 | TF-IDF #4 | 0 | Who may open FCY accounts; nothing on withdrawal limits. |
| FIS/03/2020:2-2.4 | TF-IDF #5 | 0 | Definitions only; the query does not ask what the term means. |
| FIS/03/2020:5.1 | MiniLM #3 | 0 | Exception above the limit; does not say what the limit is. |
| FIS/03/2020:7 | MiniLM #4 | 0 | Weekly report on approved excess withdrawals. |

### q02: FXD/01/2024 retention of export earnings

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:1 | TF-IDF #1 | 0 | Short title (boilerplate). |
| FXD/01/2024:15.3 | TF-IDF #5 | 0 | Pointer only ("as specified in article 6"); article 6 is labelled. |
| FXD/01/2024:A1:1.3.4-1.3.6 | MiniLM #4 | 0 | Repatriation deadlines for consignment exports, not retention. |
| FXD/01/2024:23.1 | MiniLM #5 | 0 | List of FX reports. |

### q03: large exposure limit of a bank

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/96/2025:4.3 | TF-IDF #1 | 0 | FX open-position limit, not the large exposure limit. |
| SBB/87/2024:A1:p1 | TF-IDF #2 | 0 | Blank monthly return form (boilerplate). |
| SBB/87/2024:5.1 | TF-IDF #3 | 0 | Exposures exempt from the limit; does not state the limit. |
| SBB/87/2024:9.1 | TF-IDF #4, MiniLM #1 | 0 | Board policy on large exposures; no limit. |
| SBB/87/2024:6.1 | TF-IDF #5 | 0 | How exposure value is measured. |
| SBB/88/2024:4.2 | MiniLM #2 | 0 | Related-party aggregate limit, a different limit. |
| SBB/87/2024:9.3 | MiniLM #3 | 0 | Bank's own internal limits; the query asks for the regulatory limit (exact query, read narrowly). |
| SBB/87/2024:9.2 | MiniLM #4 | 0 | Monitoring of excluded exposures. |
| SBB/88/2024:4.1 | MiniLM #5 | 0 | Related-party single limit, a different limit. |

### q04: related party transaction board approval

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/88/2024:10.4 | TF-IDF #2, MiniLM #3 | 0 | Keeps conflicted persons out of granting; not board approval (7.1 covers that). |
| SBB/88/2024:5 | TF-IDF #3 | 0 | Arm's-length terms, not approval. |
| SBB/88/2024:10.2 | TF-IDF #5 | 0 | Keep a related-party database. |
| SBB/88/2024:8.3 | MiniLM #4 | 0 | Compliance function duties. |
| SBB/88/2024:preamble:p1 | MiniLM #5 | 0 | Preamble (boilerplate). |

### q05: net open position limit

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/96/2025:A1:p2 | TF-IDF #1 | 0 | Blank report form; restates the 18% limit but forms are boilerplate. |
| SBB/96/2025:6.1.2#1 | TF-IDF #2, MiniLM #1 | 0 | How the single-currency position is computed; no limit. |
| SBB/96/2025:6.2.3-6.2.5 | TF-IDF #3 | 0 | Computation; points to the limit in Article 5 without stating it. |
| SBB/96/2025:6.2-6.2.2 | TF-IDF #4 | 0 | Computation of the overall position. |
| SBB/96/2025:4.1 | TF-IDF #5 | 0 | Which items enter the open position. |
| SBB/96/2025:10.1 | MiniLM #2 | 0 | Internal control over compliance with the limit; no limit. |
| SBB/87/2024:5.4 | MiniLM #3 | 0 | Large-exposure breach in interbank lending. |
| SBB/87/2024:9.3 | MiniLM #4 | 0 | Internal large-exposure limits, other directive. |
| SBB/96/2025:2.16-2.21 | MiniLM #5 | 0 | Definitions only. |

### q06: minimum interest rate on saving deposits

| Section | Found by | Label | Reason |
|---|---|---|---|
| NBE/INT/13/2026:3.3 | TF-IDF #2, MiniLM #3 | 0 | Time deposits, not saving deposits. |
| NBE/INT/13/2026:3.8 | TF-IDF #3 | 0 | Transition rule for old time deposits. |
| NBE/INT/13/2026:A2:p1 | TF-IDF #5, MiniLM #5 | 0 | Blank deposit-rate report form (boilerplate). |
| NBE/INT/13/2026:3.1 | MiniLM #2 | 0 | Demand deposits, not saving deposits. |
| NBE/INT/13/2026:3.6 | MiniLM #4 | 0 | Reporting rates to NBE; says nothing about a minimum. |

### q07: foreign currency account for non-resident Ethiopians

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:13.3 | TF-IDF #2, MiniLM #4 | 0 | Accounts of foreign entities (FDI, embassies, NGOs), not Ethiopians. |
| FXD/01/2024:part5 | TF-IDF #3 | 0 | Lists account types; points to article 14 with no rule of its own. |
| FXD/01/2024:A3:15.2 | TF-IDF #4 | 0 | Air tickets for resident foreigners. |
| FXD/01/2024:2.60-2.64 | TF-IDF #5 | 0 | Definition only; q07 does not ask who counts (q14 does, and has it). |
| FXD/01/2024:16.4 | MiniLM #3 | 0 | Residents' accounts abroad, the opposite case. |
| FXD/01/2024:A4:9.1 | MiniLM #5 | 0 | Travel FX sales. |

### q08: how much money can i take out of the bank in one day

| Section | Found by | Label | Reason |
|---|---|---|---|
| NBE/INT/13/2026:4.4 | TF-IDF #1 | 0 | Interbank market conduct. |
| SBB/96/2025:2.11-2.15 | TF-IDF #2 | 0 | FX position definitions. |
| SBB/90/2024:16 | TF-IDF #3 | 0 | Interpretation clause. |
| FXD/01/2024:A3:8.3 | TF-IDF #4 | 0 | Embassy staff transferring salaries. |
| SBB/87/2024:9.2 | TF-IDF #5 | 0 | Monitoring of excluded exposures. |
| FXD/01/2024:22.1 | MiniLM #2 | 0 | Banks' own FX cash holdings, not customer withdrawals. |
| SBB/96/2025:12.1 | MiniLM #3 | 0 | Fine for FX position breaches. |
| SBB/88/2024:4.2 | MiniLM #4 | 0 | Related-party limit. |
| SBB/96/2025:12.2 | MiniLM #5 | 0 | Fine for late FX reporting. |

### q09: my company exports coffee, how much of the dollars do we get to keep

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:A1:1.4 | TF-IDF #1 | 0 | Payment modes for chat, livestock, injera; not how much is kept. |
| SMIB/4/2026:13.6 | TF-IDF #2 | 0 | Register of specified persons. |
| SBB/87/2024:9.2 | TF-IDF #3 | 0 | Monitoring of excluded exposures. |
| FXD/01/2024:A2:1.2 | TF-IDF #4 | 0 | Imports without FX (franco valuta). |
| FXD/01/2024:A1:1.6#2 | TF-IDF #5, MiniLM #1 | 0 | Coffee samples a passenger may carry; not export proceeds. |
| FXD/01/2024:A1:1.3.2 | MiniLM #2 | 0 | CAD export terms and 90-day repatriation; not the retained share. |
| FXD/01/2024:A1:1.5.4-1.5.6 | MiniLM #4 | 0 | Flower minimum prices. |
| FXD/01/2024:preamble:p2 | MiniLM #5 | 0 | Table of contents (boilerplate). |

### q10: can a bank give a big loan to one of its own board members

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/90/2024:4.7 | TF-IDF #2, MiniLM #3 | 0 | Loan review function. |
| SBB/96/2025:7 | TF-IDF #3 | 0 | FX conversion rate. |
| FXD/01/2024:17.3 | TF-IDF #4 | 0 | External loan approval. |
| SBB/90/2024:2.21-2.24 | TF-IDF #5 | 0 | Loan definitions. |
| SBB/87/2024:4.3 | MiniLM #1 | 0 | General NBE power to prohibit any loan; nothing on board members. |
| SBB/90/2024:13.3 | MiniLM #2 | 0 | Disputes over provisions. |
| SBB/88/2024:12 | MiniLM #4 | 0 | 2% shareholder threshold; about shareholders, not board members. |
| SBB/88/2024:preamble:p1 | MiniLM #5 | 0 | Preamble (boilerplate). |

### q11: is there a max on how much a bank can lend to one company

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/87/2024:9.2 | TF-IDF #1 | 0 | Monitoring of excluded exposures. |
| SBB/87/2024:7.4 | TF-IDF #2 | 0 | When control makes counterparties connected; no cap. |
| SBB/87/2024:2.6-2.9 | TF-IDF #3 | 0 | Definitions only (2.8 is the 10% "large exposure" threshold, not the cap). |
| SBB/87/2024:7.10 | TF-IDF #4 | 0 | 5% trigger for checking interdependence; not a lending cap. |
| SBB/88/2024:4.1 | TF-IDF #5 | 0 | Cap for related parties only; the query is about any company. |
| SBB/90/2024:5.5 | MiniLM #1 | 0 | Mentions a single-borrower limit by name only; no cap. |
| SBB/87/2024:4.3 | MiniLM #2 | 0 | General NBE power to prohibit a loan. |
| NBE/INT/13/2026:4.1 | MiniLM #3 | 0 | Lending rates, not amounts. |
| SBB/87/2024:9.3 | MiniLM #4 | 0 | Bank's internal limits; the regulatory cap is 4.1 (paraphrase of q03, same label set). |
| SBB/88/2024:4.2 | MiniLM #5 | 0 | Related-party aggregate cap. |

### q12: whats the lowest interest the bank has to pay on my savings

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:14.3 | TF-IDF #1 | 0 | FCY account interest set by agreement; the saver's need is the general savings rate (INT 3.2). |
| SBB/90/2024:2.26 | TF-IDF #2 | 0 | Non-accrual definition. |
| NBE/INT/13/2026:preamble:p1 | TF-IDF #3 | 0 | Preamble (boilerplate), although it mentions market-set rates. |
| SBB/90/2024:2-2.4 | TF-IDF #4 | 0 | Definitions. |
| SBB/90/2024:2.16-2.20 | TF-IDF #5 | 0 | Definitions. |
| NBE/INT/13/2026:3.1 | MiniLM #2 | 0 | Demand deposits, not savings. |
| SBB/90/2024:7.6 | MiniLM #3 | 0 | Provision deductions. |
| NBE/INT/13/2026:3.3 | MiniLM #4 | 0 | Time deposits, not savings. |
| SBB/90/2024:18 | MiniLM #5 | 0 | Interest-free banking under the provisioning directive. |

### q13: how much foreign cash can i carry when i fly out of ethiopia

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:A5:2.4 | TF-IDF #1 | 0 | Forex bureau premises ("carry on the business"). |
| FXD/01/2024:A3:8.3 | TF-IDF #2 | 0 | Embassy staff taking out salary balances; a narrow salary-transfer rule, not a travel cash limit. |
| SBB/88/2024:4.4 | TF-IDF #3 | 0 | Cash collateral for related-party deals. |
| FXD/01/2024:22.5 | TF-IDF #4 | 0 | Banks may not ship cash notes abroad; not about travellers. |
| FXD/01/2024:A3:15.1 | MiniLM #3 | 0 | Air ticket sales. |
| FXD/01/2024:A1:1.6#1 | MiniLM #4 | 0 | Souvenir exports by tourists, not cash. |

### q14: my brother lives in the US, can he open a dollar account here

| Section | Found by | Label | Reason |
|---|---|---|---|
| SMIB/4/2026:S1:p4 | TF-IDF #2 | 0 | Blank application form. |
| FXD/01/2024:22.8.2#2 | TF-IDF #3 | 0 | Carrying FX when leaving; not opening an account. |
| SMIB/4/2026:10.2 | TF-IDF #4 | 0 | Agent's premium account. |
| FXD/01/2024:13.4 | TF-IDF #5 | 0 | Birr accounts for foreign entities. |
| FXD/01/2024:13.2 | MiniLM #1 | 0 | Accounts of foreign entities (FDI, embassies, NGOs), not individuals abroad. |
| FXD/01/2024:13.1 | MiniLM #2 | 0 | Same: foreign entities and their foreign employees. |
| FXD/01/2024:15.1 | MiniLM #5 | 0 | Exporters' retention accounts. |

### q15: can i buy dollars from the bank to pay school fees abroad

| Section | Found by | Label | Reason |
|---|---|---|---|
| SMIB/4/2026:11.1 | TF-IDF #1 | 0 | Agent remuneration. |
| FXD/01/2024:5.1 | TF-IDF #2 | 0 | Banks may trade FX at negotiated rates; general, nothing on school fees. |
| FXD/01/2024:12.3.3#2 | TF-IDF #3 | 0 | Travel card issuance duties. |
| FXD/01/2024:A3:3.2 | TF-IDF #4 | 0 | Shipping line account transfers. |
| FXD/01/2024:22.8.2#1 | TF-IDF #5, MiniLM #5 | 0 | Carrying purchased FX abroad; not paying fees. |
| FXD/01/2024:22.5 | MiniLM #3 | 0 | Banks' cash shipments. |
| FXD/01/2024:A2:1.4.3 | MiniLM #4 | 0 | Advance payment for imports. |

### q16: exposure limits

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/96/2025:1 | TF-IDF #1 | 0 | Short title (boilerplate). |
| SBB/87/2024:9.3 | TF-IDF #2 | 1 | Banks must set internal limits on exposures to large single or connected counterparties; an "exposure limits" reading (technical query, any reasonable reading). |
| SBB/87/2024:6.1 | TF-IDF #3, MiniLM #1 | 0 | How exposure value is measured. |
| SBB/88/2024:6.1 | TF-IDF #4, MiniLM #3 | 0 | How exposure value is measured. |
| SBB/87/2024:5.1 | TF-IDF #5 | 0 | Exposures exempt from the limit; scope, not a limit. |
| SBB/90/2024:2.27-2.27.4 | MiniLM #2 | 0 | Non-performing definitions. |
| SBB/90/2024:16 | MiniLM #4 | 0 | Interpretation clause. |

### q17: connected counterparties

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/87/2024:1 | TF-IDF #2, MiniLM #3 | 0 | Short title (boilerplate), though it names the topic. |

### q18: foreign currency position reporting to NBE

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/96/2025:6.1.2#1 | TF-IDF #2 | 0 | How positions are computed, not reported. |
| SBB/96/2025:6.1-6.1.1 | TF-IDF #3 | 0 | Same: computation. |
| FXD/01/2024:22.7-22.7.1 | TF-IDF #4 | 0 | Travellers converting FX. |
| FXD/01/2024:23.2 | TF-IDF #5, MiniLM #2 | 0 | General FX reporting via FEMOUS; not position reporting. |
| FXD/01/2024:5.2 | MiniLM #1 | 0 | Reporting exchange rates used, not positions. |
| FXD/01/2024:4.2 | MiniLM #4 | 0 | Non-bank FX dealers. |
| FXD/01/2024:5.3 | MiniLM #5 | 0 | NBE publishes indicative rate. |

### q19: penalty for exceeding the limit

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/96/2025:8.1 | TF-IDF #2 | 0 | Duty to correct an excess; no penalty. |
| SBB/88/2024:4.3 | TF-IDF #3 | 0 | Duty to report a breach; no penalty. |
| FIS/03/2020:4.3 | TF-IDF #4 | 0 | Prohibition; no penalty. |
| SBB/96/2025:4.3 | TF-IDF #5 | 0 | Duty to comply; no penalty. |
| SBB/87/2024:5.4 | MiniLM #3 | 0 | NBE may accept a breach; no penalty. |
| FXD/01/2024:24.1 | MiniLM #4 | 0 | General penalty for any violation of the FX directive; guideline: general penalty sections count only if they name the case. |

### q20: who counts as a related party

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/88/2024:10.4 | TF-IDF #1, MiniLM #5 | 0 | Conflicted persons excluded from granting; not who is a related party. |
| SBB/88/2024:1 | TF-IDF #2, MiniLM #3 | 0 | Short title (boilerplate). |
| SBB/88/2024:7.1 | TF-IDF #3 | 0 | Board approval of transactions. |
| SBB/88/2024:10.2 | TF-IDF #4, MiniLM #2 | 0 | Keep a related-party database. |
| SBB/88/2024:5 | TF-IDF #5 | 0 | Arm's-length terms. |
| SBB/88/2024:13.1 | MiniLM #4 | 0 | Bank must identify related parties; does not say who they are. |

### q21: are loan interest rates set by nbe or by the banks

| Section | Found by | Label | Reason |
|---|---|---|---|
| NBE/INT/13/2026:4.6 | TF-IDF #1, MiniLM #4 | 1 | "Lending interest rates set by the Board of Directors of each bank" must follow written criteria: answers who sets them. |
| NBE/INT/13/2026:3.8 | TF-IDF #2 | 0 | Deposit rates, not loan rates. |
| NBE/INT/13/2026:3.1 | TF-IDF #3 | 0 | Deposit rates, not loan rates. |
| FXD/01/2024:17.2-17.2.1 | TF-IDF #4 | 0 | External loan eligibility. |
| NBE/INT/13/2026:1 | TF-IDF #5, MiniLM #1 | 0 | Short title (boilerplate). |
| NBE/INT/13/2026:4.7 | MiniLM #2 | 1 | Rates set by each bank's board are submitted to NBE within 5 days: banks set them, NBE is told. |
| NBE/INT/13/2026:preamble:p1 | MiniLM #3 | 0 | Preamble (boilerplate), although it says rates are to be market-determined. |

### q22: advance payment for imports

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:8.2 | TF-IDF #1 | 0 | List of annex topics; pointer only. |
| FXD/01/2024:A1:1.3.3#1 | TF-IDF #2, MiniLM #2 | 0 | Advance payment for exports, not imports. |
| FXD/01/2024:A1:1.4 | TF-IDF #3, MiniLM #3 | 0 | Export payment modes. |
| FXD/01/2024:8.1 | TF-IDF #5 | 0 | General import permits; mentions advance payment only in the franco-valuta clause. |
| FXD/01/2024:A2:1.9 | MiniLM #4 | 0 | Suppliers' credit imports. |
| FXD/01/2024:A3:5 | MiniLM #5 | 0 | Port charges for imports. |

### q23: franco valuta imports

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:8.2 | TF-IDF #2 | 0 | List of annex topics; pointer only. |
| FXD/01/2024:A2:1.9 | TF-IDF #4 | 0 | Suppliers' credit imports. |
| FXD/01/2024:A2:1.11 | TF-IDF #5 | 0 | Diplomatic imports paid from FCY accounts; not franco valuta. |
| FXD/01/2024:A2:1.7 | MiniLM #4 | 0 | Used goods imports. |
| FXD/01/2024:A6:1.1-1.1.1#1 | MiniLM #5 | 0 | Dry-port L/C documents. |

### q24: withdrawal limit for companies vs individuals

| Section | Found by | Label | Reason |
|---|---|---|---|
| FIS/03/2020:8 | TF-IDF #1, MiniLM #3 | 0 | Penalty; does not compare the limits. |
| FIS/03/2020:4.3 | TF-IDF #2, MiniLM #2 | 0 | Pointer to the 4(2) limits without the amounts. |
| FXD/01/2024:14.1 | TF-IDF #3 | 0 | FCY account eligibility. |
| FIS/03/2020:1 | TF-IDF #4 | 0 | Short title (boilerplate). |
| FIS/03/2020:5.1 | TF-IDF #5, MiniLM #4 | 0 | Exceptional approval above the limit; not the limits. |
| FIS/03/2020:5.3 | MiniLM #5 | 0 | CEO decides exceptions. |

### n01: minimum provision for loans classified as doubtful

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/90/2024:9.1 | TF-IDF #2 | 0 | Collateral evaluation for sub-standard loans; no provision rate. |
| SBB/90/2024:15.5 | TF-IDF #4 | 0 | Provisioning of non-loan claims. |
| SBB/90/2024:6.1.7#1 | TF-IDF #5 | 0 | Restructuring rules. |
| SBB/90/2024:5.5 | MiniLM #3 | 0 | Cross-default of a borrower's loans. |
| SBB/90/2024:A1:2.1#2 | MiniLM #5 | 0 | Signs of financial difficulty. |

### n02: im 3 months behind on my car loan, does the bank count it as a bad loan now

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:17.3 | TF-IDF #1 | 0 | External loan approval. |
| FXD/01/2024:17.6 | TF-IDF #2 | 0 | External loan repayment. |
| FXD/01/2024:17.2-17.2.1 | TF-IDF #3 | 0 | External loan eligibility. |
| SBB/90/2024:2.21-2.24 | TF-IDF #4 | 0 | Loan and term definitions; nothing on arrears. |
| FXD/01/2024:17.2.3 | TF-IDF #5 | 0 | External loan eligibility. |
| SBB/90/2024:6.1.5 | MiniLM #1 | 0 | "Loss" starts at 360 days; does not cover 3 months. |
| SBB/90/2024:4.5 | MiniLM #2 | 0 | Loan review function duties. |
| NBE/INT/13/2026:4.9 | MiniLM #3 | 0 | Lending rates on old loans. |
| SBB/90/2024:7.6 | MiniLM #4 | 0 | Provision deductions. |
| SBB/90/2024:4.3-4.3.1 | MiniLM #5 | 0 | Board review of the loan book. |

### n03: can a restructured loan go back to performing

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/90/2024:F3:p2 | TF-IDF #1 | 0 | Blank report form (boilerplate). |
| SBB/90/2024:F3:p1 | TF-IDF #3, MiniLM #4 | 0 | Blank report form (boilerplate). |
| SBB/90/2024:7.7 | TF-IDF #4 | 0 | 3% provision floor. |
| FXD/01/2024:17.2-17.2.1 | TF-IDF #5 | 0 | External loan eligibility. |
| SBB/90/2024:F2:p2 | MiniLM #2 | 0 | Blank report form (boilerplate). |
| SBB/90/2024:A1:2.2#2 | MiniLM #3 | 0 | Examples of concessions; nothing on returning to performing. |

### n04: can collateral be deducted from the exposure amount

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/87/2024:A1:p1 | TF-IDF #2 | 0 | Blank return form (boilerplate). |
| SBB/88/2024:A1:p1 | TF-IDF #3 | 0 | Blank return form (boilerplate). |
| SBB/87/2024:6.1 | TF-IDF #4 | 0 | Exposure at book value; the deduction rule is 6.3 (labelled). |
| SBB/90/2024:2.25.5-2.25.6 | TF-IDF #5 | 0 | Definitions only (recovery rates). |
| SBB/90/2024:2.27-2.27.4 | MiniLM #3 | 0 | Definitions only (says classification ignores collateral, but not about deducting it). |

### n05: eligibility requirements for a microinsurance agent license

| Section | Found by | Label | Reason |
|---|---|---|---|
| SMIB/4/2026:4.8 | TF-IDF #1 | 0 | Modifying an existing licence. |
| SMIB/4/2026:4.1-4.1.3 | TF-IDF #2 | 0 | Points to the eligibility rules in 4.2, 4.3 and 4.5 (labelled) without adding any. |
| SMIB/4/2026:4.1.4-4.1.6 | TF-IDF #3 | 0 | Licence validity and the ban on unlicensed agents; not eligibility. |
| SMIB/4/2026:6.1 | TF-IDF #5 | 0 | Limits on what a licensed agent may do. |
| SMIB/4/2026:7.6 | MiniLM #2 | 0 | Refresher training after licensing. |
| SMIB/4/2026:17.1 | MiniLM #3 | 0 | Authorization for already-licensed insurance agents and brokers. |
| SMIB/4/2026:4.6 | MiniLM #5 | 0 | Where and how to submit; not eligibility. |

### n06: i have a small shop in my village, can i sell insurence for an insurance company

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:A3:7 | TF-IDF #1 | 0 | FX for reinsurance premiums. |
| FXD/01/2024:A1:1.6#1 | TF-IDF #2 | 0 | Small export items. |
| FXD/01/2024:15.2 | TF-IDF #3 | 0 | Retention rights. |
| SMIB/4/2026:17.1 | TF-IDF #4 | 0 | For people already licensed as insurance agents or brokers. |
| SMIB/4/2026:17.2 | TF-IDF #5 | 0 | Same. |
| SMIB/4/2026:preamble:p1 | MiniLM #3 | 0 | Preamble (boilerplate). |
| SMIB/4/2026:17.5 | MiniLM #4 | 0 | Brokers collecting premiums. |
| SMIB/4/2026:4.2-4.2.7 | MiniLM #5 | 0 | Entities that may be corporate agents (companies, cooperatives, NGOs, associations); a village shop owner is the individual case (4.3, labelled). |

### n07: the agent took my premium money but the insurer says it never recieved it

| Section | Found by | Label | Reason |
|---|---|---|---|
| SMIB/4/2026:6.4 | TF-IDF #3 | 0 | Exemption from the single-provider rule. |
| FXD/01/2024:A3:7 | TF-IDF #4 | 0 | Reinsurance premiums. |
| SMIB/4/2026:4.8 | TF-IDF #5 | 0 | Licence modification. |
| SMIB/4/2026:12.1 | MiniLM #4 | 0 | Commission after cessation. |
| SMIB/4/2026:8.5 | MiniLM #5 | 0 | Insurer must report agent disputes to NBE; gives the customer no answer about the premium. |

### n08: tied agent rule, can one agent work for more than one insurer

| Section | Found by | Label | Reason |
|---|---|---|---|
| SMIB/4/2026:4.9 | TF-IDF #2 | 0 | Licence fees. |
| SMIB/4/2026:4.1.4-4.1.6 | TF-IDF #3 | 0 | Licence validity and the ban on unlicensed agents. |
| FXD/01/2024:2.60-2.64 | TF-IDF #5 | 0 | FX definitions. |
| SMIB/4/2026:9.1 | MiniLM #2 | 0 | Allowable activities. |
| SMIB/4/2026:10.1 | MiniLM #3 | 0 | Premium collection. |
| SMIB/4/2026:17.1 | MiniLM #5 | 0 | Authorization of licensed insurance agents for microinsurance. |

### n09: need to pay for a house in cash, can the bank let me withdraw more than the limit

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:22.4 | TF-IDF #1 | 0 | NBE supplying FX cash to banks. |
| FIS/03/2020:8 | TF-IDF #2 | 0 | Penalty on the institution. |
| SBB/88/2024:6.3 | TF-IDF #3 | 0 | Exposure calculation. |
| SBB/87/2024:6.3 | TF-IDF #4 | 0 | Exposure calculation. |
| SBB/90/2024:2.8-2.10 | TF-IDF #5 | 0 | Definitions. |
| FIS/03/2020:4.3 | MiniLM #2 | 0 | Prohibition above the limit; the exception is 5.1 (labelled). |
| FIS/03/2020:4.2 | MiniLM #4 | 0 | States the limit, not whether it can be exceeded (the user knows there is a limit). |
| FIS/03/2020:7 | MiniLM #5 | 0 | Weekly report on approved excess withdrawals; bank's duty, not the customer's answer. |

### n10: related party transactions on arm's length terms

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/88/2024:10.4 | TF-IDF #2, MiniLM #4 | 0 | Conflicted persons excluded from granting; not the terms. |
| SBB/88/2024:preamble:p1 | TF-IDF #3, MiniLM #3 | 0 | Preamble (boilerplate). |
| SBB/88/2024:7.1 | TF-IDF #4, MiniLM #2 | 0 | Board approval; not the terms. |
| SBB/88/2024:4.4 | TF-IDF #5 | 0 | NBE may require collateral. |
| SBB/88/2024:10.3 | MiniLM #5 | 0 | Identify exposures. |

### n11: can bank employees get loans cheaper than regular customers

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:14.7 | TF-IDF #1 | 0 | FCY deposits as loan collateral. |
| FXD/01/2024:A4:8 | TF-IDF #2 | 0 | Forex bureau rate display. |
| SBB/90/2024:4.3-4.3.1 | TF-IDF #3 | 0 | Loan book review. |
| FXD/01/2024:A3:8.3 | TF-IDF #4 | 0 | Embassy staff salaries. |
| SBB/90/2024:6.1.7#1 | TF-IDF #5 | 0 | Restructuring. |
| SBB/90/2024:A1:2.1#2 | MiniLM #1 | 0 | Financial difficulty signs. |
| SBB/90/2024:5.5 | MiniLM #2 | 0 | Cross-default. |
| SBB/87/2024:4.3 | MiniLM #3 | 0 | NBE power to prohibit a loan. |
| SBB/90/2024:18 | MiniLM #4 | 0 | Interest-free banking. |
| NBE/INT/13/2026:4.1 | MiniLM #5 | 0 | Banks set lending rates freely; says nothing on staff versus customers. |

### n12: interest on fx deposits

| Section | Found by | Label | Reason |
|---|---|---|---|
| NBE/INT/13/2026:3.8 | TF-IDF #1 | 0 | Transition rule for old time deposits. |
| SBB/90/2024:2.26 | TF-IDF #2 | 0 | Interest on non-accrual loans. |
| FXD/01/2024:2.19-2.23 | TF-IDF #3 | 0 | Definitions only. |
| FXD/01/2024:10.2 | TF-IDF #4 | 0 | List of forex bureau topics. |
| SBB/96/2025:A1:p1 | TF-IDF #5, MiniLM #5 | 0 | Blank report form (boilerplate). |
| FXD/01/2024:2.37-2.40 | MiniLM #1 | 0 | Definitions only. |
| FXD/01/2024:12.3.3#1 | MiniLM #2 | 0 | Travel allowance cards. |
| FXD/01/2024:A4:9.2#1 | MiniLM #3 | 0 | Business travel FX. |
| FXD/01/2024:A4:7 | MiniLM #4 | 0 | Forex bureau exchange rates. |

### n13: which exposures are exempt from the large exposure limit

| Section | Found by | Label | Reason |
|---|---|---|---|
| SMIB/4/2026:6.4 | TF-IDF #2 | 0 | Microinsurance exemption, other topic. |
| SBB/87/2024:9.1 | TF-IDF #3 | 0 | Board policy. |
| SBB/87/2024:1 | TF-IDF #4 | 0 | Short title (boilerplate). |
| SBB/90/2024:2.27-2.27.4 | TF-IDF #5, MiniLM #5 | 0 | Non-performing definitions. |
| SBB/90/2024:16 | MiniLM #3 | 0 | Interpretation clause. |
| SBB/90/2024:6.1-6.1.1 | MiniLM #4 | 0 | Loan classification. |

### n14: what happens if the NOP limit is breached

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/90/2024:2.11-2.11.4 | TF-IDF #1 | 0 | Defaulted borrower definition. |
| SBB/88/2024:4.3 | TF-IDF #2, MiniLM #3 | 0 | Related-party breach, not the NOP limit. |
| FIS/03/2020:8 | TF-IDF #3 | 0 | Cash withdrawal penalty. |
| SBB/96/2025:4.3 | TF-IDF #4 | 0 | Duty to comply; no consequence. |
| FIS/03/2020:4.3 | TF-IDF #5 | 0 | Cash withdrawal prohibition. |
| SBB/87/2024:5.4 | MiniLM #1 | 0 | Large-exposure breach. |
| SBB/87/2024:4.2 | MiniLM #2 | 0 | Large-exposure breach reporting. |
| FIS/03/2020:6 | MiniLM #4 | 0 | Suspension of the cash directive. |
| SMIB/4/2026:18 | MiniLM #5 | 0 | Microinsurance sanctions. |

### o05: requirements to become an insurance agent

| Section | Found by | Label | Reason |
|---|---|---|---|
| SMIB/4/2026:3 | TF-IDF #1 | 0 | Scope clause (boilerplate). |
| FXD/01/2024:A3:7 | TF-IDF #2 | 0 | Reinsurance premiums. |
| SMIB/4/2026:8.2 | TF-IDF #4 | 0 | Insurer may not use agents outside the agreement. |
| SMIB/4/2026:17.2 | TF-IDF #5, MiniLM #1 | 0 | For people already licensed as insurance agents. |
| SMIB/4/2026:17.1 | MiniLM #2 | 0 | Same. |
| SMIB/4/2026:7.4 | MiniLM #3 | 1 | Mandatory 16-hour training per standardized product: a requirement to act as an agent, like 7.1/7.2 (labelled). |
| SMIB/4/2026:7.6 | MiniLM #5 | 0 | Refresher training after licensing. |

### o01: how do i get a license to run a mobile money app

| Section | Found by | Label | Reason |
|---|---|---|---|
| NBE/INT/13/2026:4.4 | TF-IDF #1 | 0 | Interbank conduct. |
| SBB/87/2024:9.2 | TF-IDF #2 | 0 | Monitoring of exclusions. |
| FXD/01/2024:A2:1.2 | TF-IDF #3 | 0 | Franco-valuta imports. |
| SMIB/4/2026:4.7.3-4.7.4 | TF-IDF #4 | 0 | Microinsurance licence renewal. |
| SMIB/4/2026:4.1-4.1.3 | TF-IDF #5 | 0 | Microinsurance agent licence. |
| FXD/01/2024:12.10 | MiniLM #1 | 0 | Licence for merchants to accept FX cash and cards; not mobile money. |
| SMIB/4/2026:4.6 | MiniLM #2 | 0 | Microinsurance application submission. |
| FXD/01/2024:12.4 | MiniLM #3 | 0 | Merchant card acceptance licence. |
| FXD/01/2024:12.9 | MiniLM #4 | 0 | Merchant FX cash licence. |
| FXD/01/2024:A5:2.1 | MiniLM #5 | 0 | Independent forex bureau licence. |

### o02: minimum paid up capital to open a new bank

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:13.4 | TF-IDF #1 | 0 | Birr accounts for foreign entities. |
| SBB/87/2024:2.10-2.14 | TF-IDF #2 | 0 | Total capital definition; no minimum. |
| FXD/01/2024:A5:2.2 | TF-IDF #3, MiniLM #2 | 0 | Birr 15 million minimum capital is for an independent forex bureau, not a bank. |
| FXD/01/2024:22.1 | TF-IDF #4 | 0 | Banks' FX cash as a share of paid-up capital. |
| SBB/96/2025:5.1 | TF-IDF #5 | 0 | FX position limit. |
| FXD/01/2024:14.2 | MiniLM #1 | 0 | Opening an FCY account (minimum USD 100 balance). |
| FXD/01/2024:16.1 | MiniLM #3 | 0 | Capital account transactions. |
| SBB/88/2024:4.2 | MiniLM #4 | 0 | Related-party limit. |
| FXD/01/2024:14.7 | MiniLM #5 | 0 | FCY deposits as collateral. |

### o03: how do i complain if my bank charges me hidden fees

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/87/2024:9.2 | TF-IDF #1 | 0 | Monitoring of exclusions. |
| FXD/01/2024:A3:5 | TF-IDF #2 | 0 | Port fees on imports. |
| SBB/90/2024:6.3 | TF-IDF #3 | 0 | Examiner powers over provisions. |
| FXD/01/2024:A2:1.2 | TF-IDF #4 | 0 | Franco-valuta imports. |
| FXD/01/2024:A3:11#2 | TF-IDF #5 | 0 | Service payments abroad. |
| FXD/01/2024:12.7 | MiniLM #1 | 0 | Unpaid card claims between banks and merchants. |
| SBB/90/2024:10.5 | MiniLM #2 | 0 | Valuer fees. |
| SBB/88/2024:11.2 | MiniLM #3 | 0 | Related-party reporting. |
| SBB/88/2024:9.2 | MiniLM #4 | 0 | External auditors. |
| FXD/01/2024:A3:6 | MiniLM #5 | 0 | Export-related charges. |

### o04: what happens to money in an account nobody touched for years

| Section | Found by | Label | Reason |
|---|---|---|---|
| NBE/INT/13/2026:4.4 | TF-IDF #1 | 0 | Interbank conduct. |
| FXD/01/2024:A5:2.3 | TF-IDF #2 | 0 | Release of a forex bureau security deposit. |
| FXD/01/2024:6.4 | TF-IDF #3 | 0 | 30-day sale of retention balances; not dormant accounts. |
| SBB/90/2024:19 | TF-IDF #4 | 0 | Transition period. |
| FIS/03/2020:2.9-2.13 | TF-IDF #5, MiniLM #2 | 0 | Definitions. |
| SBB/90/2024:2.27-2.27.4 | MiniLM #1 | 0 | Non-performing loans, including inactive overdrafts; not deposit accounts. |
| SBB/87/2024:10 | MiniLM #3 | 0 | Transition period. |
| SBB/90/2024:6.1.5 | MiniLM #4 | 0 | Loss classification (inactive overdrafts). |
| SBB/90/2024:2.26 | MiniLM #5 | 0 | Non-accrual definition. |

### o06: provisioning rules for microfinance loans

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/90/2024:4.6 | TF-IDF #1, MiniLM #1 | 0 | Sample review of microfinance-client loans at banks that were MFIs; a bank rule on loan review, not MFI provisioning. |
| SBB/90/2024:F2:p1 | TF-IDF #2 | 0 | Blank bank report form. |
| SBB/90/2024:17.1 | TF-IDF #3 | 0 | Bank reporting. |
| SBB/90/2024:6.4 | TF-IDF #4 | 0 | Examiner actions at banks. |
| SBB/90/2024:1 | TF-IDF #5 | 0 | Short title (boilerplate). |
| SBB/87/2024:2.6-2.9 | MiniLM #2 | 0 | Definition listing microfinance institutions. |
| SBB/90/2024:5.5 | MiniLM #3 | 0 | Bank cross-default rule. |
| NBE/INT/13/2026:4.1 | MiniLM #4 | 0 | Lending rates. |
| SBB/90/2024:7.7 | MiniLM #5 | 0 | Bank provision floor; the directive covers commercial banks only. |

### o07: how do i get licensed as an insurance broker

| Section | Found by | Label | Reason |
|---|---|---|---|
| SMIB/4/2026:17.1 | TF-IDF #1, MiniLM #2 | 0 | Assumes the broker is already licensed; covers only authorization for microinsurance. |
| SMIB/4/2026:17.2 | TF-IDF #2, MiniLM #1 | 0 | Same. |
| SMIB/4/2026:4.1.4-4.1.6 | TF-IDF #3 | 0 | Microinsurance agent licence validity. |
| FXD/01/2024:A3:7 | TF-IDF #4 | 0 | Reinsurance premiums. |
| SMIB/4/2026:3 | TF-IDF #5 | 0 | Scope clause. |
| SMIB/4/2026:4.5 | MiniLM #3 | 0 | Microinsurance agent application, not broker. |
| SMIB/4/2026:4.6 | MiniLM #4 | 0 | Same. |
| SMIB/4/2026:7.6 | MiniLM #5 | 0 | Refresher training. |

### o08: how many independent directors does a bank board need

| Section | Found by | Label | Reason |
|---|---|---|---|
| NBE/INT/13/2026:4.5 | TF-IDF #1, MiniLM #3 | 0 | Board sets lending rates; nothing on board composition. |
| NBE/INT/13/2026:3.4 | TF-IDF #2, MiniLM #1 | 0 | Board sets deposit rates. |
| SBB/90/2024:4.7 | TF-IDF #3 | 0 | Loan review function. |
| NBE/INT/13/2026:4.6 | TF-IDF #4 | 0 | Board's rate criteria. |
| SBB/87/2024:9.2 | TF-IDF #5 | 0 | Monitoring of exclusions. |
| SBB/88/2024:12 | MiniLM #2 | 0 | Shareholder threshold. |
| SBB/90/2024:4.1 | MiniLM #4 | 0 | Board credit policies. |
| SBB/88/2024:2.10-2.11 | MiniLM #5 | 0 | Related-party definition (mentions board members). |

No unlabelled candidates (every top-5 section was already labelled): n15.

# Pass 2: the table-2 systems

## Why

Table 2 adds five systems (headers in TF-IDF and in MiniLM, two rerankers, hybrid RRF). They put sections in their top 3 that pass 1 never looked at, because pass 1 only judged TF-IDF's and MiniLM's top 5. An unjudged section counts as wrong, so without this pass a new system could lose points for a correct answer nobody had read.

## How

- `python -m src.pool --table2` ran the five new systems on all 47 questions and listed every section in any of their top 3 that pass 1 had not judged (the blind labels plus TF-IDF's and MiniLM's top 5). Worksheet: `data/notes/pool_candidates_table2.md`.
- Each pair was judged by reading it, with the same rule and the same strictness as pass 1. The judge saw which system found each section (as in pass 1) but not the scores.
- Depth 3, because Hit Rate@3 and MRR@3 only look at the top 3.
- The two baseline systems can't be affected: every new pair lies outside their top 5, so table 1 is unchanged.

## Totals

| | Count |
|---|---|
| (question, section) pairs judged | 91 |
| judged relevant, added | 1 |
| judged not relevant | 90 |
| labels before -> after | 192 -> 193 |
| out-of-scope questions moved in | 0 |

## Added

| Question | Section | Found by | Reason |
|---|---|---|---|
| q02 | FXD/01/2024:21.3-21.3.3 | MiniLM + reranker (section only) #3 | A retention rule of its own: exporters in Special Economic Zones are exempt from article 6 and keep 100% of their FX earnings (an exception with a number). |

## Every judgement

### q01: cash withdrawal limit for individuals

| Section | Found by | Label | Reason |
|---|---|---|---|
| FIS/03/2020:4.1 | MiniLM (with headers) #3 | 0 | Policies to encourage non-cash payment; no limit. |
| FIS/03/2020:4.4 | MiniLM + reranker (with headers) #3 | 0 | How withdrawals are added up across branches and accounts; does not state the limit (like 4.3 and 5.1 in pass 1). |

### q02: FXD/01/2024 retention of export earnings

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:21.3-21.3.3 | MiniLM + reranker (section only) #3 | 1 | A retention rule of its own: exporters in Special Economic Zones are exempt from article 6 and keep 100% of their FX earnings (an exception with a number). |

### q03: large exposure limit of a bank

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/87/2024:6.3 | TF-IDF (with headers) #2 | 0 | Cash collateral may be deducted when computing exposure value; not the limit. |
| SBB/87/2024:4.2 | TF-IDF (with headers) #3, MiniLM (with headers) #3 | 0 | What a bank must do after a breach; does not state the limit. |

### q04: related party transaction board approval

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/88/2024:10.7 | TF-IDF (with headers) #3 | 0 | Exceptions are reported to board committees; not approval of transactions. |
| SBB/88/2024:10.1 | MiniLM (with headers) #3 | 0 | Heading line only ("A bank shall have policies and procedures to:"). |
| SBB/88/2024:8.4 | MiniLM + reranker (section only) #3 | 0 | Internal audit reviews and reports; not board approval. |
| SBB/88/2024:10.8 | MiniLM + reranker (with headers) #3 | 0 | Risk function monitors and reports; not board approval. |

### q05: net open position limit

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/96/2025:2.11-2.15 | MiniLM + reranker (section only) #3, MiniLM + reranker (with headers) #2 | 0 | Definitions only; the question asks for the limit, not what the term means. |

### q06: minimum interest rate on saving deposits

| Section | Found by | Label | Reason |
|---|---|---|---|
| NBE/INT/13/2026:3.5 | MiniLM (with headers) #3 | 0 | Board-set rates must be non-discriminatory; says nothing about a minimum. |
| NBE/INT/13/2026:A2:p2 | MiniLM + reranker (section only) #3 | 0 | Blank deposit-rate report form (boilerplate). |

### q07: foreign currency account for non-resident Ethiopians

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:22.7.2-22.7.4 | MiniLM + reranker (section only) #2 | 0 | Cash carried in on entry must be deposited within 90 days; a travel-cash rule, not the account's rules (article 14, labelled). |

### q08: how much money can i take out of the bank in one day

| Section | Found by | Label | Reason |
|---|---|---|---|
| FIS/03/2020:4.4 | MiniLM (with headers) #3, MiniLM + reranker (with headers) #3, Hybrid (RRF) #1 | 0 | How withdrawals are added up; does not state the limit. |
| SBB/88/2024:4.1 | Hybrid (RRF) #2 | 0 | Related-party lending limit; other topic. |

### q09: my company exports coffee, how much of the dollars do we get to keep

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:A1:1.6#1 | MiniLM + reranker (section only) #2, MiniLM + reranker (with headers) #2 | 0 | Small export items and souvenirs; nothing on retention. |
| FXD/01/2024:7.1-7.1.4 | Hybrid (RRF) #3 | 0 | Export permits and repatriation duty; does not say how much an exporter keeps. |

### q10: can a bank give a big loan to one of its own board members

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/88/2024:2.10-2.11 | MiniLM (with headers) #3 | 0 | Definition only; q10 asks whether the loan is allowed, not who counts (q20 does, and has it). |
| SBB/90/2024:5.5 | MiniLM + reranker (section only) #2 | 0 | Cross-default of a borrower's loans. |
| SBB/90/2024:4.3-4.3.1 | MiniLM + reranker (section only) #3, MiniLM + reranker (with headers) #3 | 0 | Board review of the loan book; nothing on insider loans. |

### q12: whats the lowest interest the bank has to pay on my savings

| Section | Found by | Label | Reason |
|---|---|---|---|
| NBE/INT/13/2026:A2:p2 | MiniLM (with headers) #3, MiniLM + reranker (with headers) #3 | 0 | Blank deposit-rate report form (boilerplate). |

### q13: how much foreign cash can i carry when i fly out of ethiopia

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:22.6 | MiniLM (with headers) #2, MiniLM + reranker (with headers) #1 | 0 | Birr holding limit for travellers, not foreign cash (left out on purpose when article 22 was labelled). |

### q14: my brother lives in the US, can he open a dollar account here

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:21.2.3 | MiniLM + reranker (section only) #2, MiniLM + reranker (with headers) #1 | 0 | FCY accounts for foreign employees of industrial parks, not a non-resident Ethiopian. |

### q15: can i buy dollars from the bank to pay school fees abroad

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:17.1 | MiniLM + reranker (section only) #2, MiniLM + reranker (with headers) #2 | 0 | External loan approval. |
| FXD/01/2024:4.1-4.1.5 | MiniLM + reranker (section only) #3 | 0 | General role of banks in the FX market. |
| FXD/01/2024:22.2 | Hybrid (RRF) #3 | 0 | Banks selling cash notes to NBE. |

### q16: exposure limits

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/96/2025:6.1-6.1.1 | TF-IDF (with headers) #2 | 0 | How single-currency exposure is measured; not a limit. |
| SBB/96/2025:4.3 | TF-IDF (with headers) #3 | 0 | "Comply with the overall prudential limit"; no limit of its own (5.1, labelled, has it). |
| SBB/87/2024:4.2 | MiniLM (with headers) #3 | 0 | What a bank must do after a breach; not a limit (the parallel SBB/88/2024:4.3 is not labelled either). |
| SBB/87/2024:9.1 | MiniLM + reranker (section only) #3 | 0 | Board policy contents (as for n13 in pass 1). |

### q18: foreign currency position reporting to NBE

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:part5 | MiniLM + reranker (section only) #3 | 0 | Lists FCY account types; nothing on position reporting. |
| SBB/96/2025:2.6-2.10 | Hybrid (RRF) #3 | 0 | Definitions only. |

### q19: penalty for exceeding the limit

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/96/2025:12.2 | MiniLM (with headers) #3 | 0 | Fine for late reporting, not for exceeding a limit. |

### q20: who counts as a related party

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/88/2024:11.1 | TF-IDF (with headers) #3 | 0 | Monthly reporting of related-party exposures; not who counts. |

### q21: are loan interest rates set by nbe or by the banks

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:5.3 | MiniLM + reranker (section only) #3 | 0 | Exchange rates, not loan interest rates. |

### q23: franco valuta imports

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:A1:1.6#3 | MiniLM + reranker (section only) #3, MiniLM + reranker (with headers) #3 | 0 | Export samples and re-exports; not franco valuta imports. |

### q24: withdrawal limit for companies vs individuals

| Section | Found by | Label | Reason |
|---|---|---|---|
| FIS/03/2020:4.1 | MiniLM (with headers) #3 | 0 | Policies to encourage non-cash payment; no limit. |
| FIS/03/2020:4.4 | MiniLM + reranker (with headers) #3 | 0 | How withdrawals are added up; does not state either limit. |

### n01: minimum provision for loans classified as doubtful

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/90/2024:7.4 | MiniLM (with headers) #3 | 0 | Banks may be required to hold more than the minimums; gives no rate for doubtful loans (7.3, labelled, does). |
| SBB/90/2024:6.1.4 | MiniLM + reranker (section only) #2, MiniLM + reranker (with headers) #2 | 0 | What counts as doubtful, not the provision for it. |

### n02: im 3 months behind on my car loan, does the bank count it as a bad loan now

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/90/2024:5.5 | MiniLM + reranker (section only) #2, Hybrid (RRF) #3 | 0 | Cross-default of a borrower's loans. |
| SBB/90/2024:2.27.5-2.28 | MiniLM + reranker (section only) #3 | 0 | Its 90-day rule is for overdrafts and loans without a repayment schedule; a car loan has one (2.27.3, labelled, covers it). |
| SBB/90/2024:6.1.4 | MiniLM + reranker (with headers) #2 | 0 | Doubtful starts at 180 days; does not cover 3 months (as 6.1.5 in pass 1). |
| SBB/90/2024:5.3 | MiniLM + reranker (with headers) #3 | 0 | When a bad loan can become performing again; not the question. |
| SBB/87/2024:4.3 | Hybrid (RRF) #2 | 0 | NBE may prohibit lending; other topic. |

### n03: can a restructured loan go back to performing

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/90/2024:5.4 | MiniLM + reranker (section only) #2, MiniLM + reranker (with headers) #2 | 0 | Reporting of restructured and restored loans; the conditions are in 5.3 (labelled). |

### n04: can collateral be deducted from the exposure amount

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/90/2024:9.1 | TF-IDF (with headers) #2 | 0 | Evaluate collateral status; not whether it can be deducted (as in pass 1 for n01). |
| SBB/90/2024:6.1.6 | MiniLM (with headers) #3 | 0 | "Unlikely to pay" classification. |

### n06: i have a small shop in my village, can i sell insurence for an insurance company

| Section | Found by | Label | Reason |
|---|---|---|---|
| SMIB/4/2026:S2:p5 | MiniLM (with headers) #2 | 0 | Blank register form (boilerplate). |
| FXD/01/2024:A2:1.4.1#2 | MiniLM + reranker (with headers) #2 | 0 | Import documents (insurance certificate); other topic. |

### n07: the agent took my premium money but the insurer says it never recieved it

| Section | Found by | Label | Reason |
|---|---|---|---|
| SMIB/4/2026:15.4 | MiniLM (with headers) #3 | 0 | The insurer's right to recover from its agent; the customer's answer (the insurer is liable) is 15.3, labelled. |

### n08: tied agent rule, can one agent work for more than one insurer

| Section | Found by | Label | Reason |
|---|---|---|---|
| SMIB/4/2026:17.3 | MiniLM (with headers) #1 | 0 | Pointer listing which articles apply to insurance agents; nothing on serving several insurers. |
| SMIB/4/2026:17.4 | MiniLM (with headers) #2 | 0 | Same as 17.3, for brokers. |
| SMIB/4/2026:8.3 | MiniLM + reranker (section only) #3 | 0 | No services outside the agency agreement; not the single-insurer rule. |
| SMIB/4/2026:6.1 | Hybrid (RRF) #3 | 0 | Services limited to licence categories and the agreement; not the single-insurer rule (6.2, labelled). |

### n09: need to pay for a house in cash, can the bank let me withdraw more than the limit

| Section | Found by | Label | Reason |
|---|---|---|---|
| FIS/03/2020:4.4 | TF-IDF (with headers) #3, MiniLM + reranker (with headers) #2 | 0 | How withdrawals are added up; not the exception process (5.x, labelled). |

### n11: can bank employees get loans cheaper than regular customers

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/90/2024:2.16-2.20 | MiniLM (with headers) #2 | 0 | Definitions only, other terms. |
| SBB/90/2024:2-2.4 | MiniLM + reranker (with headers) #3 | 0 | Definitions only, other terms. |

### n12: interest on fx deposits

| Section | Found by | Label | Reason |
|---|---|---|---|
| NBE/INT/13/2026:3.2 | TF-IDF (with headers) #2 | 0 | Saving rates in general; nothing on foreign-currency deposits (FXD 14.3, labelled, covers them). |
| NBE/INT/13/2026:3.3 | TF-IDF (with headers) #3 | 0 | Time deposit rates in general; same as 3.2. |
| FXD/01/2024:A5:2.2 | MiniLM (with headers) #1 | 0 | Forex bureau licence capital; the deposit mentioned is a security deposit. |
| FXD/01/2024:A5:2.3 | MiniLM (with headers) #2, MiniLM + reranker (with headers) #2 | 0 | Release of a forex bureau's security deposit. |
| FXD/01/2024:22.2 | MiniLM (with headers) #3 | 0 | Banks selling cash notes to NBE. |
| FXD/01/2024:6.4 | MiniLM + reranker (section only) #1 | 0 | Retention account balances must be sold within 30 days; nothing on interest. |
| FXD/01/2024:23.1 | MiniLM + reranker (section only) #2 | 0 | List of FX reports. |
| FXD/01/2024:10.1 | MiniLM + reranker (section only) #3, Hybrid (RRF) #2 | 0 | Forex bureau authorization. |
| FXD/01/2024:14.7 | MiniLM + reranker (with headers) #3 | 0 | The FCY deposit can serve as loan collateral; nothing on interest. |

### n13: which exposures are exempt from the large exposure limit

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/87/2024:6.1 | TF-IDF (with headers) #1, MiniLM (with headers) #1 | 0 | How exposure value is measured. |
| SBB/87/2024:9.2 | TF-IDF (with headers) #3, MiniLM (with headers) #3 | 0 | Banks must monitor excluded exposures; points to article 5 without saying which they are. |
| SBB/87/2024:4.1 | MiniLM (with headers) #2 | 0 | The limit itself, not what is exempt from it. |
| SBB/87/2024:9.3 | MiniLM + reranker (section only) #2 | 0 | Internal limits; not exemptions. |

### o02: minimum paid up capital to open a new bank

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/96/2025:2.16-2.21 | MiniLM (with headers) #1 | 0 | Definitions only; nothing on bank capital to open a bank. |

### o03: how do i complain if my bank charges me hidden fees

| Section | Found by | Label | Reason |
|---|---|---|---|
| SMIB/4/2026:11.1 | TF-IDF (with headers) #3 | 0 | How insurers pay their agents. |
| SBB/96/2025:12.4 | MiniLM (with headers) #1 | 0 | Fines for misreporting FX positions. |
| SBB/88/2024:10.1 | MiniLM (with headers) #3 | 0 | Heading line only. |
| FXD/01/2024:11.7 | MiniLM + reranker (section only) #3, MiniLM + reranker (with headers) #3, Hybrid (RRF) #2 | 0 | Remittance providers must disclose their fees; says nothing about complaining to a bank. |
| FXD/01/2024:12.3.3#2 | Hybrid (RRF) #3 | 0 | Banks must tell travellers the card fees; not a complaint route. |

### o04: what happens to money in an account nobody touched for years

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:15.2 | MiniLM (with headers) #3 | 0 | Retention account rights; nothing on dormant accounts. |
| SBB/90/2024:6.1.4 | MiniLM + reranker (with headers) #3 | 0 | Doubtful loans; other topic. |
| SBB/88/2024:15 | Hybrid (RRF) #3 | 0 | Transition period for related-party limits. |

### o06: provisioning rules for microfinance loans

| Section | Found by | Label | Reason |
|---|---|---|---|
| SBB/90/2024:F2:p2 | TF-IDF (with headers) #2, Hybrid (RRF) #3 | 0 | Blank form, and a bank-only rule: microfinance institutions are not covered. |
| SBB/90/2024:7.1 | TF-IDF (with headers) #3, MiniLM + reranker (with headers) #3 | 0 | Bank-only provisioning rule; microfinance institutions are not covered. |
| SBB/90/2024:7.4 | MiniLM (with headers) #3 | 0 | Bank-only provisioning rule. |
| SBB/90/2024:7.6 | MiniLM + reranker (section only) #2 | 0 | Bank-only provisioning rule. |
| SBB/90/2024:4.5 | MiniLM + reranker (with headers) #2 | 0 | Bank loan review duties. |

### o07: how do i get licensed as an insurance broker

| Section | Found by | Label | Reason |
|---|---|---|---|
| SMIB/4/2026:17.4 | MiniLM (with headers) #1 | 0 | Which articles apply to brokers already licensed; not how to get licensed. |
| SMIB/4/2026:17.5 | MiniLM + reranker (section only) #3, MiniLM + reranker (with headers) #3 | 0 | Licensed brokers collecting premiums; not how to get licensed. |

### o08: how many independent directors does a bank board need

| Section | Found by | Label | Reason |
|---|---|---|---|
| FXD/01/2024:A5:1.2 | TF-IDF (with headers) #3 | 0 | Naming of independent forex bureaus; "independent" in another sense. |
| SBB/87/2024:2.10-2.14 | MiniLM (with headers) #3 | 0 | Definitions only; nothing on board composition. |
| SBB/90/2024:4.3-4.3.1 | MiniLM + reranker (section only) #1, MiniLM + reranker (with headers) #1 | 0 | Board's loan review duty; nothing on board composition. |
| SBB/90/2024:4.4 | MiniLM + reranker (with headers) #3 | 0 | Board's record keeping; nothing on board composition. |
