### q01 (exact): cash withdrawal limit for individuals
Correct: FIS/03/2020:4

- TF-IDF: MISS (RR 0.00) - FIS/03/2020:8 (0.366), FIS/03/2020:1 (0.294), FIS/03/2020:5 (0.267)
- MiniLM: HIT (RR 1.00) - **FIS/03/2020:4** (0.671), FIS/03/2020:8 (0.650), FIS/03/2020:5 (0.601)

### q02 (exact): FXD/01/2024 retention of export earnings
Correct: FXD/01/2024:15, FXD/01/2024:6

- TF-IDF: HIT (RR 0.50) - FXD/01/2024:1 (0.514), **FXD/01/2024:15** (0.247), FXD/01/2024:0 (0.241)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:6** (0.557), **FXD/01/2024:15** (0.535), FXD/01/2024:23 (0.510)

### q03 (exact): large exposure limit of a bank
Correct: SBB/87/2024:4

- TF-IDF: MISS (RR 0.00) - SBB/87/2024:6 (0.288), SBB/88/2024:6 (0.288), SBB/87/2024:A1.0 (0.283)
- MiniLM: HIT (RR 1.00) - **SBB/87/2024:4** (0.791), SBB/88/2024:4 (0.731), SBB/87/2024:9 (0.696)

### q04 (exact): related party transaction board approval
Correct: SBB/88/2024:7

- TF-IDF: HIT (RR 1.00) - **SBB/88/2024:7** (0.440), SBB/88/2024:10 (0.300), SBB/88/2024:11 (0.214)
- MiniLM: HIT (RR 1.00) - **SBB/88/2024:7** (0.684), SBB/88/2024:10 (0.573), SBB/88/2024:0 (0.507)

### q05 (exact): net open position limit
Correct: SBB/96/2025:5

- TF-IDF: MISS (RR 0.00) - SBB/96/2025:A1.4 (0.741), SBB/96/2025:A1.3 (0.438), SBB/96/2025:6 (0.431)
- MiniLM: MISS (RR 0.00) - SBB/96/2025:A1.4 (0.325), SBB/87/2024:4 (0.316), SBB/88/2024:4 (0.288)

### q06 (exact): minimum interest rate on saving deposits
Correct: NBE/INT/13/2026:3

- TF-IDF: HIT (RR 1.00) - **NBE/INT/13/2026:3** (0.184), NBE/INT/13/2026:A3.0 (0.152), NBE/INT/13/2026:0 (0.130)
- MiniLM: HIT (RR 1.00) - **NBE/INT/13/2026:3** (0.575), NBE/INT/13/2026:A3.0 (0.510), NBE/INT/13/2026:A4.0 (0.507)

### q07 (exact): foreign currency account for non-resident Ethiopians
Correct: FXD/01/2024:14

- TF-IDF: HIT (RR 1.00) - **FXD/01/2024:14** (0.474), FXD/01/2024:13 (0.271), FXD/01/2024:22 (0.237)
- MiniLM: HIT (RR 0.33) - FXD/01/2024:A3.15 (0.794), FXD/01/2024:A4.9 (0.788), **FXD/01/2024:14** (0.771)

### q08 (paraphrase): how much money can i take out of the bank in one day
Correct: FIS/03/2020:4

- TF-IDF: MISS (RR 0.00) - SBB/96/2025:8 (0.172), SBB/87/2024:7 (0.155), SBB/88/2024:4 (0.151)
- MiniLM: HIT (RR 0.50) - FXD/01/2024:22 (0.466), **FIS/03/2020:4** (0.454), SBB/88/2024:4 (0.432)

### q09 (paraphrase): my company exports coffee, how much of the dollars do we get to keep
Correct: FXD/01/2024:15, FXD/01/2024:6

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:7 (0.148), FXD/01/2024:A1.1 (0.131), FXD/01/2024:A6.2 (0.118)
- MiniLM: MISS (RR 0.00) - FXD/01/2024:A6.2 (0.391), FXD/01/2024:7 (0.377), FXD/01/2024:A3.14 (0.357)

### q10 (paraphrase): can a bank give a big loan to one of its own board members
Correct: SBB/88/2024:4, SBB/88/2024:7

- TF-IDF: HIT (RR 0.50) - FXD/01/2024:17 (0.206), **SBB/88/2024:7** (0.177), FXD/01/2024:18 (0.168)
- MiniLM: HIT (RR 0.33) - SBB/88/2024:0 (0.450), NBE/INT/13/2026:4 (0.442), **SBB/88/2024:7** (0.431)

### q11 (paraphrase): is there a max on how much a bank can lend to one company
Correct: SBB/87/2024:4

- TF-IDF: MISS (RR 0.00) - SBB/87/2024:7 (0.159), SBB/87/2024:2 (0.153), SBB/88/2024:4 (0.148)
- MiniLM: HIT (RR 0.50) - SBB/88/2024:4 (0.488), **SBB/87/2024:4** (0.476), NBE/INT/13/2026:4 (0.439)

### q12 (paraphrase): whats the lowest interest the bank has to pay on my savings
Correct: NBE/INT/13/2026:3

- TF-IDF: MISS (RR 0.00) - NBE/INT/13/2026:0 (0.241), SBB/87/2024:2 (0.183), NBE/INT/13/2026:4 (0.179)
- MiniLM: HIT (RR 0.50) - NBE/INT/13/2026:A3.0 (0.407), **NBE/INT/13/2026:3** (0.404), NBE/INT/13/2026:A4.0 (0.402)

### q13 (paraphrase): how much foreign cash can i carry when i fly out of ethiopia
Correct: FXD/01/2024:12, FXD/01/2024:22, FXD/01/2024:A4.9

- TF-IDF: HIT (RR 1.00) - **FXD/01/2024:22** (0.157), **FXD/01/2024:A4.9** (0.132), NBE/INT/13/2026:2 (0.128)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:A4.9** (0.719), FXD/01/2024:A3.15 (0.694), FXD/01/2024:A3.3 (0.616)

### q14 (paraphrase): my brother lives in the US, can he open a dollar account here
Correct: FXD/01/2024:14

- TF-IDF: HIT (RR 1.00) - **FXD/01/2024:14** (0.186), FXD/01/2024:22 (0.097), FXD/01/2024:A3.3 (0.092)
- MiniLM: HIT (RR 0.50) - FXD/01/2024:13 (0.449), **FXD/01/2024:14** (0.443), FXD/01/2024:A4.9 (0.425)

### q15 (paraphrase): can i buy dollars from the bank to pay school fees abroad
Correct: FXD/01/2024:9, FXD/01/2024:A3.10

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:22 (0.151), FXD/01/2024:A1.1 (0.148), FXD/01/2024:2 (0.127)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:A3.10** (0.600), FXD/01/2024:A3.5 (0.424), FXD/01/2024:A3.3 (0.406)

### q16 (technical): exposure limits
Correct: SBB/87/2024:4, SBB/88/2024:4, SBB/96/2025:5

- TF-IDF: MISS (RR 0.00) - SBB/96/2025:1 (0.332), SBB/87/2024:6 (0.281), SBB/88/2024:6 (0.280)
- MiniLM: HIT (RR 1.00) - **SBB/87/2024:4** (0.648), **SBB/88/2024:4** (0.463), SBB/87/2024:6 (0.448)

### q17 (technical): connected counterparties
Correct: SBB/87/2024:2, SBB/87/2024:7

- TF-IDF: HIT (RR 0.50) - SBB/87/2024:1 (0.382), **SBB/87/2024:7** (0.322), SBB/87/2024:4 (0.180)
- MiniLM: HIT (RR 1.00) - **SBB/87/2024:7** (0.606), SBB/87/2024:1 (0.566), SBB/87/2024:11 (0.317)

### q18 (technical): foreign currency position reporting to NBE
Correct: SBB/96/2025:9

- TF-IDF: MISS (RR 0.00) - SBB/96/2025:6 (0.333), SBB/96/2025:A1.3 (0.322), SBB/96/2025:A1.4 (0.297)
- MiniLM: HIT (RR 1.00) - **SBB/96/2025:9** (0.668), FXD/01/2024:23 (0.631), SBB/96/2025:A1.8 (0.618)

### q19 (technical): penalty for exceeding the limit
Correct: FIS/03/2020:8, SBB/96/2025:12

- TF-IDF: HIT (RR 1.00) - **FIS/03/2020:8** (0.600), SBB/96/2025:8 (0.147), FIS/03/2020:5 (0.123)
- MiniLM: HIT (RR 1.00) - **FIS/03/2020:8** (0.628), SBB/87/2024:4 (0.431), **SBB/96/2025:12** (0.426)

### q20 (technical): who counts as a related party
Correct: SBB/88/2024:12, SBB/88/2024:2

- TF-IDF: HIT (RR 0.50) - SBB/88/2024:10 (0.355), **SBB/88/2024:12** (0.301), SBB/88/2024:1 (0.299)
- MiniLM: HIT (RR 0.50) - SBB/88/2024:13 (0.437), **SBB/88/2024:12** (0.408), SBB/88/2024:1 (0.363)

### q21 (technical): are loan interest rates set by nbe or by the banks
Correct: NBE/INT/13/2026:4

- TF-IDF: MISS (RR 0.00) - NBE/INT/13/2026:3 (0.326), FXD/01/2024:17 (0.323), NBE/INT/13/2026:A1.0 (0.305)
- MiniLM: HIT (RR 0.50) - NBE/INT/13/2026:0 (0.638), **NBE/INT/13/2026:4** (0.628), NBE/INT/13/2026:1 (0.597)

### q22 (technical): advance payment for imports
Correct: FXD/01/2024:A2.1

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:8 (0.413), FXD/01/2024:A3.13 (0.217), FXD/01/2024:A3.12 (0.198)
- MiniLM: MISS (RR 0.00) - FXD/01/2024:A6.3 (0.607), FXD/01/2024:A3.5 (0.604), FXD/01/2024:A3.1 (0.543)

### q23 (technical): franco valuta imports
Correct: FXD/01/2024:2, FXD/01/2024:8

- TF-IDF: HIT (RR 1.00) - **FXD/01/2024:8** (0.296), FXD/01/2024:A3.5 (0.049), FXD/01/2024:A2.1 (0.037)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:8** (0.363), FXD/01/2024:A6.1 (0.311), FXD/01/2024:A3.5 (0.306)

### q24 (technical): withdrawal limit for companies vs individuals
Correct: FIS/03/2020:4

- TF-IDF: MISS (RR 0.00) - FIS/03/2020:8 (0.279), FIS/03/2020:1 (0.224), FIS/03/2020:5 (0.183)
- MiniLM: HIT (RR 1.00) - **FIS/03/2020:4** (0.518), FIS/03/2020:8 (0.513), FIS/03/2020:5 (0.489)
