### q01 (exact): cash withdrawal limit for individuals
Correct: FIS/03/2020:4.2

- TF-IDF: MISS (RR 0.00) - FIS/03/2020:8 (0.457), FIS/03/2020:4.3 (0.390), FIS/03/2020:1 (0.348)
- MiniLM: HIT (RR 1.00) - **FIS/03/2020:4.2** (0.730), FIS/03/2020:8 (0.660), FIS/03/2020:5.1 (0.648)

### q02 (exact): FXD/01/2024 retention of export earnings
Correct: FXD/01/2024:15.1, FXD/01/2024:15.2, FXD/01/2024:21.3-21.3.3, FXD/01/2024:6.2, FXD/01/2024:6.3, FXD/01/2024:6.4, FXD/01/2024:6.5, FXD/01/2024:6.6, FXD/01/2024:6.7

- TF-IDF: HIT (RR 0.50) - FXD/01/2024:1 (0.578), **FXD/01/2024:6.7** (0.217), **FXD/01/2024:6.5** (0.205)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:6.4** (0.710), **FXD/01/2024:6.5** (0.625), **FXD/01/2024:6.7** (0.590)

### q03 (exact): large exposure limit of a bank
Correct: SBB/87/2024:4.1

- TF-IDF: MISS (RR 0.00) - SBB/96/2025:4.3 (0.279), SBB/87/2024:A1:p1 (0.275), SBB/87/2024:5.1 (0.266)
- MiniLM: MISS (RR 0.00) - SBB/87/2024:9.1 (0.683), SBB/88/2024:4.2 (0.658), SBB/87/2024:9.3 (0.621)

### q04 (exact): related party transaction board approval
Correct: SBB/88/2024:7.1, SBB/88/2024:7.2

- TF-IDF: HIT (RR 1.00) - **SBB/88/2024:7.1** (0.465), SBB/88/2024:10.4 (0.295), SBB/88/2024:5 (0.247)
- MiniLM: HIT (RR 1.00) - **SBB/88/2024:7.1** (0.600), **SBB/88/2024:7.2** (0.585), SBB/88/2024:10.4 (0.486)

### q05 (exact): net open position limit
Correct: SBB/96/2025:5.1, SBB/96/2025:5.2, SBB/96/2025:5.3

- TF-IDF: MISS (RR 0.00) - SBB/96/2025:A1:p2 (0.557), SBB/96/2025:6.1.2#1 (0.532), SBB/96/2025:6.2.3-6.2.5 (0.296)
- MiniLM: MISS (RR 0.00) - SBB/96/2025:6.1.2#1 (0.347), SBB/96/2025:10.1 (0.335), SBB/87/2024:5.4 (0.333)

### q06 (exact): minimum interest rate on saving deposits
Correct: NBE/INT/13/2026:3.2, NBE/INT/13/2026:3.4

- TF-IDF: HIT (RR 1.00) - **NBE/INT/13/2026:3.2** (0.462), NBE/INT/13/2026:3.3 (0.198), NBE/INT/13/2026:3.8 (0.190)
- MiniLM: HIT (RR 1.00) - **NBE/INT/13/2026:3.2** (0.575), NBE/INT/13/2026:3.1 (0.560), NBE/INT/13/2026:3.3 (0.556)

### q07 (exact): foreign currency account for non-resident Ethiopians
Correct: FXD/01/2024:14.1, FXD/01/2024:14.2, FXD/01/2024:14.3, FXD/01/2024:14.4, FXD/01/2024:14.5, FXD/01/2024:14.6, FXD/01/2024:14.7

- TF-IDF: HIT (RR 1.00) - **FXD/01/2024:14.5** (0.480), FXD/01/2024:13.3 (0.452), FXD/01/2024:part5 (0.369)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:14.1** (0.847), **FXD/01/2024:14.5** (0.835), FXD/01/2024:16.4 (0.815)

### q08 (paraphrase): how much money can i take out of the bank in one day
Correct: FIS/03/2020:4.2

- TF-IDF: MISS (RR 0.00) - NBE/INT/13/2026:4.4 (0.178), SBB/96/2025:2.11-2.15 (0.176), SBB/90/2024:16 (0.176)
- MiniLM: HIT (RR 1.00) - **FIS/03/2020:4.2** (0.544), FXD/01/2024:22.1 (0.465), SBB/96/2025:12.1 (0.434)

### q09 (paraphrase): my company exports coffee, how much of the dollars do we get to keep
Correct: FXD/01/2024:15.1, FXD/01/2024:15.2, FXD/01/2024:6.2, FXD/01/2024:6.3, FXD/01/2024:6.4, FXD/01/2024:6.5, FXD/01/2024:6.6, FXD/01/2024:6.7

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:A1:1.4 (0.147), SMIB/4/2026:13.6 (0.132), SBB/87/2024:9.2 (0.118)
- MiniLM: HIT (RR 0.33) - FXD/01/2024:A1:1.6#2 (0.449), FXD/01/2024:A1:1.3.2 (0.410), **FXD/01/2024:6.5** (0.403)

### q10 (paraphrase): can a bank give a big loan to one of its own board members
Correct: SBB/88/2024:4.1, SBB/88/2024:4.2, SBB/88/2024:5, SBB/88/2024:7.1, SBB/88/2024:7.2

- TF-IDF: HIT (RR 1.00) - **SBB/88/2024:7.1** (0.185), SBB/90/2024:4.7 (0.159), SBB/96/2025:7 (0.157)
- MiniLM: MISS (RR 0.00) - SBB/87/2024:4.3 (0.564), SBB/90/2024:13.3 (0.506), SBB/90/2024:4.7 (0.494)

### q11 (paraphrase): is there a max on how much a bank can lend to one company
Correct: SBB/87/2024:4.1

- TF-IDF: MISS (RR 0.00) - SBB/87/2024:9.2 (0.171), SBB/87/2024:7.4 (0.166), SBB/87/2024:2.6-2.9 (0.155)
- MiniLM: MISS (RR 0.00) - SBB/90/2024:5.5 (0.503), SBB/87/2024:4.3 (0.499), NBE/INT/13/2026:4.1 (0.472)

### q12 (paraphrase): whats the lowest interest the bank has to pay on my savings
Correct: NBE/INT/13/2026:3.2, NBE/INT/13/2026:3.4

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:14.3 (0.231), SBB/90/2024:2.26 (0.215), NBE/INT/13/2026:preamble:p1 (0.181)
- MiniLM: HIT (RR 1.00) - **NBE/INT/13/2026:3.2** (0.524), NBE/INT/13/2026:3.1 (0.441), SBB/90/2024:7.6 (0.439)

### q13 (paraphrase): how much foreign cash can i carry when i fly out of ethiopia
Correct: FXD/01/2024:22.7.2-22.7.4, FXD/01/2024:22.8.2#1, FXD/01/2024:22.8.2#2, FXD/01/2024:22.8.3-22.8.4, FXD/01/2024:22.8.5, FXD/01/2024:A4:10, FXD/01/2024:A4:9.1, FXD/01/2024:A4:9.2#1, FXD/01/2024:A4:9.2#2

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:A5:2.4 (0.207), FXD/01/2024:A3:8.3 (0.187), SBB/88/2024:4.4 (0.167)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:A4:9.2#2** (0.784), **FXD/01/2024:A4:9.1** (0.735), FXD/01/2024:A3:15.1 (0.717)

### q14 (paraphrase): my brother lives in the US, can he open a dollar account here
Correct: FXD/01/2024:14.1, FXD/01/2024:14.2, FXD/01/2024:14.3, FXD/01/2024:14.4, FXD/01/2024:14.5, FXD/01/2024:14.6, FXD/01/2024:14.7, FXD/01/2024:2.60-2.64

- TF-IDF: HIT (RR 1.00) - **FXD/01/2024:14.4** (0.278), SMIB/4/2026:S1:p4 (0.172), FXD/01/2024:22.8.2#2 (0.127)
- MiniLM: HIT (RR 0.33) - FXD/01/2024:13.2 (0.500), FXD/01/2024:13.1 (0.493), **FXD/01/2024:14.1** (0.481)

### q15 (paraphrase): can i buy dollars from the bank to pay school fees abroad
Correct: FXD/01/2024:A3:10#1, FXD/01/2024:A3:10#2, FXD/01/2024:A3:11#2, FXD/01/2024:A4:9.1

- TF-IDF: MISS (RR 0.00) - SMIB/4/2026:11.1 (0.164), FXD/01/2024:5.1 (0.131), FXD/01/2024:12.3.3#2 (0.128)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:A3:10#1** (0.701), **FXD/01/2024:A3:10#2** (0.544), FXD/01/2024:22.5 (0.449)

### q16 (technical): exposure limits
Correct: SBB/87/2024:4.1, SBB/87/2024:9.3, SBB/88/2024:4.1, SBB/88/2024:4.2, SBB/96/2025:5.1, SBB/96/2025:5.2, SBB/96/2025:5.3

- TF-IDF: HIT (RR 0.50) - SBB/96/2025:1 (0.377), **SBB/87/2024:9.3** (0.363), SBB/87/2024:6.1 (0.265)
- MiniLM: MISS (RR 0.00) - SBB/87/2024:6.1 (0.460), SBB/90/2024:2.27-2.27.4 (0.451), SBB/88/2024:6.1 (0.442)

### q17 (technical): connected counterparties
Correct: SBB/87/2024:2.6-2.9, SBB/87/2024:4.1, SBB/87/2024:7.1, SBB/87/2024:7.10, SBB/87/2024:7.2, SBB/87/2024:7.3, SBB/87/2024:7.4, SBB/87/2024:7.5, SBB/87/2024:7.6, SBB/87/2024:7.7, SBB/87/2024:7.8-7.8.3, SBB/87/2024:7.8.4-7.8.7, SBB/87/2024:7.9

- TF-IDF: HIT (RR 1.00) - **SBB/87/2024:7.3** (0.522), SBB/87/2024:1 (0.401), **SBB/87/2024:7.7** (0.356)
- MiniLM: HIT (RR 1.00) - **SBB/87/2024:7.2** (0.685), **SBB/87/2024:7.3** (0.616), SBB/87/2024:1 (0.593)

### q18 (technical): foreign currency position reporting to NBE
Correct: SBB/96/2025:12.2, SBB/96/2025:9.1, SBB/96/2025:9.2, SBB/96/2025:A1:p1, SBB/96/2025:A1:p2

- TF-IDF: HIT (RR 1.00) - **SBB/96/2025:A1:p2** (0.372), SBB/96/2025:6.1.2#1 (0.355), SBB/96/2025:6.1-6.1.1 (0.289)
- MiniLM: HIT (RR 0.33) - FXD/01/2024:5.2 (0.721), FXD/01/2024:23.2 (0.707), **SBB/96/2025:9.1** (0.696)

### q19 (technical): penalty for exceeding the limit
Correct: FIS/03/2020:8, SBB/96/2025:12.1, SBB/96/2025:12.3, SBB/96/2025:8.3

- TF-IDF: HIT (RR 1.00) - **FIS/03/2020:8** (0.460), SBB/96/2025:8.1 (0.256), SBB/88/2024:4.3 (0.183)
- MiniLM: HIT (RR 1.00) - **FIS/03/2020:8** (0.606), **SBB/96/2025:12.1** (0.516), SBB/87/2024:5.4 (0.480)

### q20 (technical): who counts as a related party
Correct: SBB/88/2024:12, SBB/88/2024:2.10-2.11, SBB/88/2024:2.5-2.8

- TF-IDF: MISS (RR 0.00) - SBB/88/2024:10.4 (0.461), SBB/88/2024:1 (0.345), SBB/88/2024:7.1 (0.328)
- MiniLM: HIT (RR 1.00) - **SBB/88/2024:2.10-2.11** (0.516), SBB/88/2024:10.2 (0.468), SBB/88/2024:1 (0.420)

### q21 (technical): are loan interest rates set by nbe or by the banks
Correct: NBE/INT/13/2026:4.1, NBE/INT/13/2026:4.2, NBE/INT/13/2026:4.3, NBE/INT/13/2026:4.5, NBE/INT/13/2026:4.6, NBE/INT/13/2026:4.7

- TF-IDF: HIT (RR 1.00) - **NBE/INT/13/2026:4.6** (0.380), NBE/INT/13/2026:3.8 (0.319), NBE/INT/13/2026:3.1 (0.286)
- MiniLM: HIT (RR 0.50) - NBE/INT/13/2026:1 (0.633), **NBE/INT/13/2026:4.7** (0.604), NBE/INT/13/2026:preamble:p1 (0.603)

### q22 (technical): advance payment for imports
Correct: FXD/01/2024:A2:1.3, FXD/01/2024:A2:1.4.3

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:8.2 (0.442), FXD/01/2024:A1:1.3.3#1 (0.419), FXD/01/2024:A1:1.4 (0.289)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:A2:1.4.3** (0.628), FXD/01/2024:A1:1.3.3#1 (0.616), FXD/01/2024:A1:1.4 (0.603)

### q23 (technical): franco valuta imports
Correct: FXD/01/2024:2.41-2.45, FXD/01/2024:8.1, FXD/01/2024:A2:1.2

- TF-IDF: HIT (RR 1.00) - **FXD/01/2024:8.1** (0.252), FXD/01/2024:8.2 (0.249), **FXD/01/2024:2.41-2.45** (0.149)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:2.41-2.45** (0.418), **FXD/01/2024:8.1** (0.393), **FXD/01/2024:A2:1.2** (0.347)

### q24 (technical): withdrawal limit for companies vs individuals
Correct: FIS/03/2020:4.2

- TF-IDF: MISS (RR 0.00) - FIS/03/2020:8 (0.348), FIS/03/2020:4.3 (0.301), FXD/01/2024:14.1 (0.286)
- MiniLM: HIT (RR 1.00) - **FIS/03/2020:4.2** (0.615), FIS/03/2020:4.3 (0.548), FIS/03/2020:8 (0.523)

### n01 (exact): minimum provision for loans classified as doubtful
Correct: SBB/90/2024:7.3, SBB/90/2024:7.5, SBB/90/2024:7.6, SBB/90/2024:7.7

- TF-IDF: HIT (RR 1.00) - **SBB/90/2024:7.3** (0.453), SBB/90/2024:9.1 (0.263), **SBB/90/2024:7.5** (0.227)
- MiniLM: HIT (RR 1.00) - **SBB/90/2024:7.7** (0.633), **SBB/90/2024:7.3** (0.600), SBB/90/2024:5.5 (0.597)

### n02 (paraphrase): im 3 months behind on my car loan, does the bank count it as a bad loan now
Correct: SBB/90/2024:2.11-2.11.4, SBB/90/2024:2.27-2.27.4, SBB/90/2024:2.8-2.10, SBB/90/2024:6.1.2, SBB/90/2024:6.1.3

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:17.3 (0.233), FXD/01/2024:17.6 (0.219), FXD/01/2024:17.2-17.2.1 (0.210)
- MiniLM: MISS (RR 0.00) - SBB/90/2024:6.1.5 (0.495), SBB/90/2024:4.5 (0.487), NBE/INT/13/2026:4.9 (0.469)

### n03 (technical): can a restructured loan go back to performing
Correct: SBB/90/2024:5.3, SBB/90/2024:6.1.7#1, SBB/90/2024:6.1.7#2

- TF-IDF: HIT (RR 0.50) - SBB/90/2024:F3:p2 (0.331), **SBB/90/2024:6.1.7#2** (0.237), SBB/90/2024:F3:p1 (0.198)
- MiniLM: HIT (RR 1.00) - **SBB/90/2024:6.1.7#1** (0.510), SBB/90/2024:F2:p2 (0.509), SBB/90/2024:A1:2.2#2 (0.471)

### n04 (technical): can collateral be deducted from the exposure amount
Correct: SBB/87/2024:6.3, SBB/88/2024:6.3, SBB/90/2024:7.6, SBB/90/2024:7.7, SBB/90/2024:8.2, SBB/90/2024:9.3

- TF-IDF: HIT (RR 1.00) - **SBB/90/2024:8.2** (0.412), SBB/87/2024:A1:p1 (0.205), SBB/88/2024:A1:p1 (0.205)
- MiniLM: HIT (RR 1.00) - **SBB/90/2024:8.2** (0.668), **SBB/90/2024:7.6** (0.651), SBB/90/2024:2.27-2.27.4 (0.645)

### n05 (exact): eligibility requirements for a microinsurance agent license
Correct: SMIB/4/2026:4.2-4.2.7, SMIB/4/2026:4.2.8, SMIB/4/2026:4.3, SMIB/4/2026:4.4, SMIB/4/2026:4.5, SMIB/4/2026:6.5, SMIB/4/2026:7.1, SMIB/4/2026:7.2

- TF-IDF: MISS (RR 0.00) - SMIB/4/2026:4.8 (0.488), SMIB/4/2026:4.1-4.1.3 (0.419), SMIB/4/2026:4.1.4-4.1.6 (0.405)
- MiniLM: HIT (RR 1.00) - **SMIB/4/2026:4.5** (0.769), SMIB/4/2026:7.6 (0.739), SMIB/4/2026:17.1 (0.730)

### n06 (paraphrase): i have a small shop in my village, can i sell insurence for an insurance company
Correct: SMIB/4/2026:4.1-4.1.3, SMIB/4/2026:4.1.4-4.1.6, SMIB/4/2026:4.3, SMIB/4/2026:4.5, SMIB/4/2026:7.2, SMIB/4/2026:8.1

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:A3:7 (0.200), FXD/01/2024:A1:1.6#1 (0.161), FXD/01/2024:15.2 (0.133)
- MiniLM: HIT (RR 1.00) - **SMIB/4/2026:4.5** (0.463), **SMIB/4/2026:4.3** (0.428), SMIB/4/2026:preamble:p1 (0.427)

### n07 (paraphrase): the agent took my premium money but the insurer says it never recieved it
Correct: SMIB/4/2026:10.1, SMIB/4/2026:10.4, SMIB/4/2026:10.5, SMIB/4/2026:15.3

- TF-IDF: HIT (RR 1.00) - **SMIB/4/2026:10.4** (0.167), **SMIB/4/2026:10.5** (0.165), SMIB/4/2026:6.4 (0.162)
- MiniLM: HIT (RR 1.00) - **SMIB/4/2026:10.4** (0.622), **SMIB/4/2026:10.5** (0.591), **SMIB/4/2026:10.1** (0.536)

### n08 (technical): tied agent rule, can one agent work for more than one insurer
Correct: SMIB/4/2026:13.2, SMIB/4/2026:4.8, SMIB/4/2026:6.2, SMIB/4/2026:6.3, SMIB/4/2026:6.4, SMIB/4/2026:8.1

- TF-IDF: HIT (RR 1.00) - **SMIB/4/2026:13.2** (0.363), SMIB/4/2026:4.9 (0.238), SMIB/4/2026:4.1.4-4.1.6 (0.217)
- MiniLM: HIT (RR 1.00) - **SMIB/4/2026:6.2** (0.603), SMIB/4/2026:9.1 (0.551), SMIB/4/2026:10.1 (0.548)

### n09 (paraphrase): need to pay for a house in cash, can the bank let me withdraw more than the limit
Correct: FIS/03/2020:5.1, FIS/03/2020:5.2, FIS/03/2020:5.3

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:22.4 (0.177), FIS/03/2020:8 (0.165), SBB/88/2024:6.3 (0.165)
- MiniLM: HIT (RR 1.00) - **FIS/03/2020:5.1** (0.573), FIS/03/2020:4.3 (0.545), **FIS/03/2020:5.2** (0.539)

### n10 (exact): related party transactions on arm's length terms
Correct: SBB/88/2024:5, SBB/88/2024:9.4

- TF-IDF: HIT (RR 1.00) - **SBB/88/2024:9.4** (0.377), SBB/88/2024:10.4 (0.288), SBB/88/2024:preamble:p1 (0.279)
- MiniLM: HIT (RR 1.00) - **SBB/88/2024:9.4** (0.577), SBB/88/2024:7.1 (0.440), SBB/88/2024:preamble:p1 (0.435)

### n11 (paraphrase): can bank employees get loans cheaper than regular customers
Correct: SBB/88/2024:5

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:14.7 (0.164), FXD/01/2024:A4:8 (0.154), SBB/90/2024:4.3-4.3.1 (0.148)
- MiniLM: MISS (RR 0.00) - SBB/90/2024:A1:2.1#2 (0.474), SBB/90/2024:5.5 (0.447), SBB/87/2024:4.3 (0.446)

### n12 (technical): interest on fx deposits
Correct: FXD/01/2024:14.3, FXD/01/2024:14.6

- TF-IDF: MISS (RR 0.00) - NBE/INT/13/2026:3.8 (0.223), SBB/90/2024:2.26 (0.163), FXD/01/2024:2.19-2.23 (0.146)
- MiniLM: MISS (RR 0.00) - FXD/01/2024:2.37-2.40 (0.516), FXD/01/2024:12.3.3#1 (0.496), FXD/01/2024:A4:9.2#1 (0.492)

### n13 (exact): which exposures are exempt from the large exposure limit
Correct: SBB/87/2024:5.1, SBB/87/2024:5.2, SBB/87/2024:5.3, SBB/87/2024:5.4

- TF-IDF: HIT (RR 1.00) - **SBB/87/2024:5.1** (0.255), SMIB/4/2026:6.4 (0.249), SBB/87/2024:9.1 (0.221)
- MiniLM: HIT (RR 1.00) - **SBB/87/2024:5.2** (0.497), **SBB/87/2024:5.1** (0.489), SBB/90/2024:16 (0.484)

### n14 (technical): what happens if the NOP limit is breached
Correct: SBB/96/2025:11, SBB/96/2025:12.1, SBB/96/2025:12.3, SBB/96/2025:8.1, SBB/96/2025:8.2, SBB/96/2025:8.3

- TF-IDF: MISS (RR 0.00) - SBB/90/2024:2.11-2.11.4 (0.169), SBB/88/2024:4.3 (0.149), FIS/03/2020:8 (0.129)
- MiniLM: MISS (RR 0.00) - SBB/87/2024:5.4 (0.516), SBB/87/2024:4.2 (0.466), SBB/88/2024:4.3 (0.464)

### n15 (exact): approval of external loans and suppliers credit
Correct: FXD/01/2024:17.1, FXD/01/2024:17.2-17.2.1, FXD/01/2024:17.2.2, FXD/01/2024:17.2.3, FXD/01/2024:17.2.4, FXD/01/2024:17.2.5, FXD/01/2024:17.3, FXD/01/2024:17.4, FXD/01/2024:18.1, FXD/01/2024:18.2-18.2.3, FXD/01/2024:18.2.4, FXD/01/2024:18.3, FXD/01/2024:18.4, FXD/01/2024:A2:1.5.5-1.5.8, FXD/01/2024:A2:1.9

- TF-IDF: HIT (RR 1.00) - **FXD/01/2024:17.3** (0.419), **FXD/01/2024:A2:1.9** (0.365), FXD/01/2024:A2:1.10 (0.316)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:17.3** (0.743), **FXD/01/2024:17.2.3** (0.702), **FXD/01/2024:17.2.2** (0.692)

### o05 (paraphrase): requirements to become an insurance agent
Correct: SMIB/4/2026:4.1-4.1.3, SMIB/4/2026:4.1.4-4.1.6, SMIB/4/2026:4.2-4.2.7, SMIB/4/2026:4.2.8, SMIB/4/2026:4.3, SMIB/4/2026:4.4, SMIB/4/2026:4.5, SMIB/4/2026:6.5, SMIB/4/2026:7.1, SMIB/4/2026:7.2, SMIB/4/2026:7.4

- TF-IDF: HIT (RR 0.33) - SMIB/4/2026:3 (0.246), FXD/01/2024:A3:7 (0.246), **SMIB/4/2026:4.1.4-4.1.6** (0.224)
- MiniLM: HIT (RR 0.33) - SMIB/4/2026:17.2 (0.633), SMIB/4/2026:17.1 (0.582), **SMIB/4/2026:7.4** (0.567)
