### q01 (exact): cash withdrawal limit for individuals
Correct: FIS/03/2020:4.2

- TF-IDF: MISS (RR 0.00) - FIS/03/2020:8 (0.457), FIS/03/2020:4.3 (0.390), FIS/03/2020:1 (0.348)
- MiniLM: HIT (RR 1.00) - **FIS/03/2020:4.2** (0.730), FIS/03/2020:8 (0.660), FIS/03/2020:5.1 (0.648)
- TF-IDF (with headers): MISS (RR 0.00) - FIS/03/2020:4.3 (0.482), FIS/03/2020:8 (0.465), FIS/03/2020:5.1 (0.413)
- MiniLM (with headers): HIT (RR 1.00) - **FIS/03/2020:4.2** (0.735), FIS/03/2020:4.3 (0.734), FIS/03/2020:4.1 (0.714)
- MiniLM + reranker (section only): HIT (RR 1.00) - **FIS/03/2020:4.2** (7.045), FIS/03/2020:2-2.4 (3.400), FIS/03/2020:7 (3.013)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **FIS/03/2020:4.2** (7.364), FIS/03/2020:2-2.4 (4.671), FIS/03/2020:4.4 (4.052)
- Hybrid (RRF): MISS (RR 0.00) - FIS/03/2020:8 (0.033), FIS/03/2020:4.3 (0.032), FIS/03/2020:1 (0.031)

### q02 (exact): FXD/01/2024 retention of export earnings
Correct: FXD/01/2024:15.1, FXD/01/2024:15.2, FXD/01/2024:21.3-21.3.3, FXD/01/2024:6.2, FXD/01/2024:6.3, FXD/01/2024:6.4, FXD/01/2024:6.5, FXD/01/2024:6.6, FXD/01/2024:6.7

- TF-IDF: HIT (RR 0.50) - FXD/01/2024:1 (0.578), **FXD/01/2024:6.7** (0.217), **FXD/01/2024:6.5** (0.205)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:6.4** (0.710), **FXD/01/2024:6.5** (0.625), **FXD/01/2024:6.7** (0.590)
- TF-IDF (with headers): HIT (RR 1.00) - **FXD/01/2024:6.7** (0.448), **FXD/01/2024:6.5** (0.428), FXD/01/2024:15.3 (0.369)
- MiniLM (with headers): HIT (RR 1.00) - **FXD/01/2024:6.5** (0.772), **FXD/01/2024:6.4** (0.768), **FXD/01/2024:6.7** (0.718)
- MiniLM + reranker (section only): HIT (RR 1.00) - **FXD/01/2024:6.4** (4.685), **FXD/01/2024:6.5** (2.622), **FXD/01/2024:21.3-21.3.3** (2.483)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **FXD/01/2024:6.4** (8.061), **FXD/01/2024:6.5** (7.836), **FXD/01/2024:6.2** (6.460)
- Hybrid (RRF): HIT (RR 1.00) - **FXD/01/2024:6.5** (0.032), **FXD/01/2024:6.7** (0.032), FXD/01/2024:1 (0.031)

### q03 (exact): large exposure limit of a bank
Correct: SBB/87/2024:4.1

- TF-IDF: MISS (RR 0.00) - SBB/96/2025:4.3 (0.279), SBB/87/2024:A1:p1 (0.275), SBB/87/2024:5.1 (0.266)
- MiniLM: MISS (RR 0.00) - SBB/87/2024:9.1 (0.683), SBB/88/2024:4.2 (0.658), SBB/87/2024:9.3 (0.621)
- TF-IDF (with headers): MISS (RR 0.00) - SBB/87/2024:6.1 (0.380), SBB/87/2024:6.3 (0.354), SBB/87/2024:4.2 (0.340)
- MiniLM (with headers): HIT (RR 1.00) - **SBB/87/2024:4.1** (0.764), SBB/87/2024:9.3 (0.751), SBB/87/2024:4.2 (0.742)
- MiniLM + reranker (section only): MISS (RR 0.00) - SBB/87/2024:9.3 (6.064), SBB/87/2024:5.1 (5.864), SBB/87/2024:9.1 (5.676)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **SBB/87/2024:4.1** (8.005), SBB/87/2024:9.3 (6.959), SBB/87/2024:5.1 (6.682)
- Hybrid (RRF): MISS (RR 0.00) - SBB/87/2024:9.1 (0.032), SBB/87/2024:5.1 (0.030), SBB/96/2025:4.3 (0.030)

### q04 (exact): related party transaction board approval
Correct: SBB/88/2024:7.1, SBB/88/2024:7.2

- TF-IDF: HIT (RR 1.00) - **SBB/88/2024:7.1** (0.465), SBB/88/2024:10.4 (0.295), SBB/88/2024:5 (0.247)
- MiniLM: HIT (RR 1.00) - **SBB/88/2024:7.1** (0.600), **SBB/88/2024:7.2** (0.585), SBB/88/2024:10.4 (0.486)
- TF-IDF (with headers): HIT (RR 1.00) - **SBB/88/2024:7.1** (0.588), SBB/88/2024:10.2 (0.450), SBB/88/2024:10.7 (0.434)
- MiniLM (with headers): HIT (RR 1.00) - **SBB/88/2024:7.2** (0.701), **SBB/88/2024:7.1** (0.697), SBB/88/2024:10.1 (0.647)
- MiniLM + reranker (section only): HIT (RR 1.00) - **SBB/88/2024:7.1** (7.366), SBB/88/2024:preamble:p1 (3.365), SBB/88/2024:8.4 (3.135)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **SBB/88/2024:7.1** (8.910), **SBB/88/2024:7.2** (8.820), SBB/88/2024:10.8 (5.398)
- Hybrid (RRF): HIT (RR 1.00) - **SBB/88/2024:7.1** (0.033), SBB/88/2024:10.4 (0.032), **SBB/88/2024:7.2** (0.032)

### q05 (exact): net open position limit
Correct: SBB/96/2025:5.1, SBB/96/2025:5.2, SBB/96/2025:5.3

- TF-IDF: MISS (RR 0.00) - SBB/96/2025:A1:p2 (0.557), SBB/96/2025:6.1.2#1 (0.532), SBB/96/2025:6.2.3-6.2.5 (0.296)
- MiniLM: MISS (RR 0.00) - SBB/96/2025:6.1.2#1 (0.347), SBB/96/2025:10.1 (0.335), SBB/87/2024:5.4 (0.333)
- TF-IDF (with headers): HIT (RR 0.33) - SBB/96/2025:A1:p2 (0.548), SBB/96/2025:6.1.2#1 (0.521), **SBB/96/2025:5.2** (0.289)
- MiniLM (with headers): HIT (RR 0.33) - SBB/96/2025:2.16-2.21 (0.326), SBB/96/2025:6.1.2#1 (0.317), **SBB/96/2025:5.1** (0.314)
- MiniLM + reranker (section only): MISS (RR 0.00) - SBB/96/2025:2.16-2.21 (5.741), SBB/96/2025:6.2.3-6.2.5 (5.036), SBB/96/2025:2.11-2.15 (3.853)
- MiniLM + reranker (with headers): MISS (RR 0.00) - SBB/96/2025:2.16-2.21 (6.180), SBB/96/2025:2.11-2.15 (6.045), SBB/96/2025:6.1.2#1 (4.338)
- Hybrid (RRF): MISS (RR 0.00) - SBB/96/2025:6.1.2#1 (0.033), SBB/96/2025:6.2.3-6.2.5 (0.031), SBB/96/2025:4.1 (0.030)

### q06 (exact): minimum interest rate on saving deposits
Correct: NBE/INT/13/2026:3.2, NBE/INT/13/2026:3.4

- TF-IDF: HIT (RR 1.00) - **NBE/INT/13/2026:3.2** (0.462), NBE/INT/13/2026:3.3 (0.198), NBE/INT/13/2026:3.8 (0.190)
- MiniLM: HIT (RR 1.00) - **NBE/INT/13/2026:3.2** (0.575), NBE/INT/13/2026:3.1 (0.560), NBE/INT/13/2026:3.3 (0.556)
- TF-IDF (with headers): HIT (RR 1.00) - **NBE/INT/13/2026:3.2** (0.379), NBE/INT/13/2026:3.8 (0.216), **NBE/INT/13/2026:3.4** (0.213)
- MiniLM (with headers): HIT (RR 1.00) - **NBE/INT/13/2026:3.2** (0.569), **NBE/INT/13/2026:3.4** (0.528), NBE/INT/13/2026:3.5 (0.519)
- MiniLM + reranker (section only): HIT (RR 0.50) - NBE/INT/13/2026:A2:p1 (3.352), **NBE/INT/13/2026:3.2** (2.079), NBE/INT/13/2026:A2:p2 (2.011)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **NBE/INT/13/2026:3.2** (3.317), NBE/INT/13/2026:A2:p1 (2.067), **NBE/INT/13/2026:3.4** (1.929)
- Hybrid (RRF): HIT (RR 1.00) - **NBE/INT/13/2026:3.2** (0.033), NBE/INT/13/2026:3.3 (0.032), NBE/INT/13/2026:3.8 (0.031)

### q07 (exact): foreign currency account for non-resident Ethiopians
Correct: FXD/01/2024:14.1, FXD/01/2024:14.2, FXD/01/2024:14.3, FXD/01/2024:14.4, FXD/01/2024:14.5, FXD/01/2024:14.6, FXD/01/2024:14.7

- TF-IDF: HIT (RR 1.00) - **FXD/01/2024:14.5** (0.480), FXD/01/2024:13.3 (0.452), FXD/01/2024:part5 (0.369)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:14.1** (0.847), **FXD/01/2024:14.5** (0.835), FXD/01/2024:16.4 (0.815)
- TF-IDF (with headers): HIT (RR 1.00) - **FXD/01/2024:14.5** (0.555), FXD/01/2024:13.3 (0.438), **FXD/01/2024:14.1** (0.420)
- MiniLM (with headers): HIT (RR 1.00) - **FXD/01/2024:14.5** (0.840), FXD/01/2024:2.60-2.64 (0.821), **FXD/01/2024:14.1** (0.815)
- MiniLM + reranker (section only): HIT (RR 1.00) - **FXD/01/2024:14.5** (9.373), FXD/01/2024:22.7.2-22.7.4 (8.383), FXD/01/2024:13.3 (8.314)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **FXD/01/2024:14.5** (9.888), **FXD/01/2024:14.1** (9.080), **FXD/01/2024:14.6** (9.038)
- Hybrid (RRF): HIT (RR 1.00) - **FXD/01/2024:14.5** (0.033), FXD/01/2024:13.3 (0.032), **FXD/01/2024:14.1** (0.031)

### q08 (paraphrase): how much money can i take out of the bank in one day
Correct: FIS/03/2020:4.2

- TF-IDF: MISS (RR 0.00) - NBE/INT/13/2026:4.4 (0.178), SBB/96/2025:2.11-2.15 (0.176), SBB/90/2024:16 (0.176)
- MiniLM: HIT (RR 1.00) - **FIS/03/2020:4.2** (0.544), FXD/01/2024:22.1 (0.465), SBB/96/2025:12.1 (0.434)
- TF-IDF (with headers): MISS (RR 0.00) - SBB/96/2025:2.11-2.15 (0.179), SBB/90/2024:16 (0.169), FXD/01/2024:A3:8.3 (0.163)
- MiniLM (with headers): HIT (RR 1.00) - **FIS/03/2020:4.2** (0.517), FXD/01/2024:22.1 (0.458), FIS/03/2020:4.4 (0.430)
- MiniLM + reranker (section only): HIT (RR 1.00) - **FIS/03/2020:4.2** (-0.387), SBB/96/2025:12.2 (-4.912), FXD/01/2024:22.1 (-5.472)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **FIS/03/2020:4.2** (-2.087), FXD/01/2024:22.1 (-6.032), FIS/03/2020:4.4 (-6.582)
- Hybrid (RRF): MISS (RR 0.00) - FIS/03/2020:4.4 (0.029), SBB/88/2024:4.1 (0.028), SBB/96/2025:12.2 (0.026)

### q09 (paraphrase): my company exports coffee, how much of the dollars do we get to keep
Correct: FXD/01/2024:15.1, FXD/01/2024:15.2, FXD/01/2024:6.2, FXD/01/2024:6.3, FXD/01/2024:6.4, FXD/01/2024:6.5, FXD/01/2024:6.6, FXD/01/2024:6.7

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:A1:1.4 (0.147), SMIB/4/2026:13.6 (0.132), SBB/87/2024:9.2 (0.118)
- MiniLM: HIT (RR 0.33) - FXD/01/2024:A1:1.6#2 (0.449), FXD/01/2024:A1:1.3.2 (0.410), **FXD/01/2024:6.5** (0.403)
- TF-IDF (with headers): MISS (RR 0.00) - FXD/01/2024:A1:1.4 (0.137), FXD/01/2024:A2:1.2 (0.113), SBB/87/2024:9.2 (0.103)
- MiniLM (with headers): MISS (RR 0.00) - FXD/01/2024:A1:1.6#2 (0.470), FXD/01/2024:A1:1.3.2 (0.404), FXD/01/2024:A1:1.5.4-1.5.6 (0.393)
- MiniLM + reranker (section only): MISS (RR 0.00) - FXD/01/2024:A1:1.6#2 (-4.782), FXD/01/2024:A1:1.6#1 (-7.001), FXD/01/2024:A1:1.3.2 (-7.488)
- MiniLM + reranker (with headers): MISS (RR 0.00) - FXD/01/2024:A1:1.6#2 (-4.928), FXD/01/2024:A1:1.6#1 (-7.541), FXD/01/2024:A1:1.3.2 (-7.811)
- Hybrid (RRF): HIT (RR 0.50) - FXD/01/2024:A1:1.6#2 (0.032), **FXD/01/2024:6.5** (0.028), FXD/01/2024:7.1-7.1.4 (0.028)

### q10 (paraphrase): can a bank give a big loan to one of its own board members
Correct: SBB/88/2024:4.1, SBB/88/2024:4.2, SBB/88/2024:5, SBB/88/2024:7.1, SBB/88/2024:7.2

- TF-IDF: HIT (RR 1.00) - **SBB/88/2024:7.1** (0.185), SBB/90/2024:4.7 (0.159), SBB/96/2025:7 (0.157)
- MiniLM: MISS (RR 0.00) - SBB/87/2024:4.3 (0.564), SBB/90/2024:13.3 (0.506), SBB/90/2024:4.7 (0.494)
- TF-IDF (with headers): HIT (RR 0.50) - SBB/90/2024:4.7 (0.169), **SBB/88/2024:7.1** (0.165), FXD/01/2024:17.3 (0.153)
- MiniLM (with headers): MISS (RR 0.00) - SBB/87/2024:4.3 (0.516), SBB/90/2024:4.7 (0.500), SBB/88/2024:2.10-2.11 (0.468)
- MiniLM + reranker (section only): MISS (RR 0.00) - SBB/90/2024:13.3 (-5.562), SBB/90/2024:5.5 (-5.633), SBB/90/2024:4.3-4.3.1 (-6.528)
- MiniLM + reranker (with headers): MISS (RR 0.00) - SBB/87/2024:4.3 (-6.801), SBB/90/2024:13.3 (-7.223), SBB/90/2024:4.3-4.3.1 (-7.294)
- Hybrid (RRF): HIT (RR 0.50) - SBB/90/2024:4.7 (0.032), **SBB/88/2024:7.1** (0.031), SBB/90/2024:13.3 (0.029)

### q11 (paraphrase): is there a max on how much a bank can lend to one company
Correct: SBB/87/2024:4.1

- TF-IDF: MISS (RR 0.00) - SBB/87/2024:9.2 (0.171), SBB/87/2024:7.4 (0.166), SBB/87/2024:2.6-2.9 (0.155)
- MiniLM: MISS (RR 0.00) - SBB/90/2024:5.5 (0.503), SBB/87/2024:4.3 (0.499), NBE/INT/13/2026:4.1 (0.472)
- TF-IDF (with headers): MISS (RR 0.00) - SBB/87/2024:2.6-2.9 (0.154), SBB/87/2024:7.4 (0.149), SBB/87/2024:9.2 (0.148)
- MiniLM (with headers): MISS (RR 0.00) - SBB/87/2024:4.3 (0.511), SBB/87/2024:2.6-2.9 (0.455), SBB/88/2024:4.2 (0.443)
- MiniLM + reranker (section only): MISS (RR 0.00) - SBB/90/2024:5.5 (-0.938), FIS/03/2020:4.2 (-3.096), NBE/INT/13/2026:4.1 (-3.893)
- MiniLM + reranker (with headers): MISS (RR 0.00) - SBB/90/2024:5.5 (-4.235), FIS/03/2020:4.2 (-4.962), SBB/88/2024:4.1 (-7.599)
- Hybrid (RRF): MISS (RR 0.00) - SBB/87/2024:2.6-2.9 (0.030), SBB/88/2024:4.1 (0.027), SBB/88/2024:4.2 (0.027)

### q12 (paraphrase): whats the lowest interest the bank has to pay on my savings
Correct: NBE/INT/13/2026:3.2, NBE/INT/13/2026:3.4

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:14.3 (0.231), SBB/90/2024:2.26 (0.215), NBE/INT/13/2026:preamble:p1 (0.181)
- MiniLM: HIT (RR 1.00) - **NBE/INT/13/2026:3.2** (0.524), NBE/INT/13/2026:3.1 (0.441), SBB/90/2024:7.6 (0.439)
- TF-IDF (with headers): MISS (RR 0.00) - SBB/90/2024:2.26 (0.203), FXD/01/2024:14.3 (0.192), NBE/INT/13/2026:preamble:p1 (0.183)
- MiniLM (with headers): HIT (RR 1.00) - **NBE/INT/13/2026:3.2** (0.470), **NBE/INT/13/2026:3.4** (0.406), NBE/INT/13/2026:A2:p2 (0.399)
- MiniLM + reranker (section only): HIT (RR 1.00) - **NBE/INT/13/2026:3.2** (-5.793), SBB/90/2024:7.6 (-7.629), NBE/INT/13/2026:3.3 (-8.420)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **NBE/INT/13/2026:3.2** (-8.086), **NBE/INT/13/2026:3.4** (-8.820), SBB/90/2024:7.6 (-9.148)
- Hybrid (RRF): HIT (RR 0.33) - FXD/01/2024:14.3 (0.029), SBB/90/2024:2-2.4 (0.029), **NBE/INT/13/2026:3.2** (0.028)

### q13 (paraphrase): how much foreign cash can i carry when i fly out of ethiopia
Correct: FXD/01/2024:22.7.2-22.7.4, FXD/01/2024:22.8.2#1, FXD/01/2024:22.8.2#2, FXD/01/2024:22.8.3-22.8.4, FXD/01/2024:22.8.5, FXD/01/2024:A4:10, FXD/01/2024:A4:9.1, FXD/01/2024:A4:9.2#1, FXD/01/2024:A4:9.2#2

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:A5:2.4 (0.207), FXD/01/2024:A3:8.3 (0.187), SBB/88/2024:4.4 (0.167)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:A4:9.2#2** (0.784), **FXD/01/2024:A4:9.1** (0.735), FXD/01/2024:A3:15.1 (0.717)
- TF-IDF (with headers): MISS (RR 0.00) - FXD/01/2024:A5:2.4 (0.187), FXD/01/2024:22.5 (0.176), FXD/01/2024:A3:8.3 (0.167)
- MiniLM (with headers): HIT (RR 1.00) - **FXD/01/2024:A4:9.2#2** (0.757), FXD/01/2024:22.6 (0.713), **FXD/01/2024:22.8.3-22.8.4** (0.701)
- MiniLM + reranker (section only): HIT (RR 1.00) - **FXD/01/2024:22.8.2#2** (5.736), **FXD/01/2024:A4:9.2#2** (4.682), **FXD/01/2024:22.8.2#1** (4.160)
- MiniLM + reranker (with headers): HIT (RR 0.50) - FXD/01/2024:22.6 (6.601), **FXD/01/2024:22.8.2#2** (6.334), **FXD/01/2024:22.8.3-22.8.4** (4.964)
- Hybrid (RRF): HIT (RR 1.00) - **FXD/01/2024:A4:9.2#2** (0.031), FXD/01/2024:A3:8.3 (0.030), FXD/01/2024:A3:15.1 (0.030)

### q14 (paraphrase): my brother lives in the US, can he open a dollar account here
Correct: FXD/01/2024:14.1, FXD/01/2024:14.2, FXD/01/2024:14.3, FXD/01/2024:14.4, FXD/01/2024:14.5, FXD/01/2024:14.6, FXD/01/2024:14.7, FXD/01/2024:2.60-2.64

- TF-IDF: HIT (RR 1.00) - **FXD/01/2024:14.4** (0.278), SMIB/4/2026:S1:p4 (0.172), FXD/01/2024:22.8.2#2 (0.127)
- MiniLM: HIT (RR 0.33) - FXD/01/2024:13.2 (0.500), FXD/01/2024:13.1 (0.493), **FXD/01/2024:14.1** (0.481)
- TF-IDF (with headers): HIT (RR 1.00) - **FXD/01/2024:14.4** (0.264), SMIB/4/2026:S1:p4 (0.158), FXD/01/2024:22.8.2#2 (0.127)
- MiniLM (with headers): HIT (RR 0.50) - FXD/01/2024:13.2 (0.439), **FXD/01/2024:14.2** (0.436), FXD/01/2024:13.1 (0.426)
- MiniLM + reranker (section only): HIT (RR 0.33) - FXD/01/2024:13.1 (-8.393), FXD/01/2024:21.2.3 (-8.515), **FXD/01/2024:14.1** (-8.525)
- MiniLM + reranker (with headers): HIT (RR 0.50) - FXD/01/2024:21.2.3 (-9.246), **FXD/01/2024:14.1** (-9.490), FXD/01/2024:13.1 (-9.500)
- Hybrid (RRF): HIT (RR 0.50) - FXD/01/2024:13.2 (0.031), **FXD/01/2024:14.2** (0.030), **FXD/01/2024:14.1** (0.029)

### q15 (paraphrase): can i buy dollars from the bank to pay school fees abroad
Correct: FXD/01/2024:A3:10#1, FXD/01/2024:A3:10#2, FXD/01/2024:A3:11#2, FXD/01/2024:A4:9.1

- TF-IDF: MISS (RR 0.00) - SMIB/4/2026:11.1 (0.164), FXD/01/2024:5.1 (0.131), FXD/01/2024:12.3.3#2 (0.128)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:A3:10#1** (0.701), **FXD/01/2024:A3:10#2** (0.544), FXD/01/2024:22.5 (0.449)
- TF-IDF (with headers): MISS (RR 0.00) - SMIB/4/2026:11.1 (0.186), FXD/01/2024:12.3.3#2 (0.124), FXD/01/2024:5.1 (0.118)
- MiniLM (with headers): HIT (RR 1.00) - **FXD/01/2024:A3:10#1** (0.685), **FXD/01/2024:A3:10#2** (0.586), FXD/01/2024:A2:1.4.3 (0.447)
- MiniLM + reranker (section only): HIT (RR 1.00) - **FXD/01/2024:A3:10#1** (-0.094), FXD/01/2024:17.1 (-6.157), FXD/01/2024:4.1-4.1.5 (-7.124)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **FXD/01/2024:A3:10#1** (-0.908), FXD/01/2024:17.1 (-6.855), FXD/01/2024:22.5 (-7.566)
- Hybrid (RRF): MISS (RR 0.00) - FXD/01/2024:22.8.2#1 (0.031), FXD/01/2024:22.5 (0.030), FXD/01/2024:22.2 (0.029)

### q16 (technical): exposure limits
Correct: SBB/87/2024:4.1, SBB/87/2024:9.3, SBB/88/2024:4.1, SBB/88/2024:4.2, SBB/96/2025:5.1, SBB/96/2025:5.2, SBB/96/2025:5.3

- TF-IDF: HIT (RR 0.50) - SBB/96/2025:1 (0.377), **SBB/87/2024:9.3** (0.363), SBB/87/2024:6.1 (0.265)
- MiniLM: MISS (RR 0.00) - SBB/87/2024:6.1 (0.460), SBB/90/2024:2.27-2.27.4 (0.451), SBB/88/2024:6.1 (0.442)
- TF-IDF (with headers): MISS (RR 0.00) - SBB/96/2025:1 (0.415), SBB/96/2025:6.1-6.1.1 (0.345), SBB/96/2025:4.3 (0.339)
- MiniLM (with headers): HIT (RR 1.00) - **SBB/87/2024:4.1** (0.644), SBB/87/2024:6.1 (0.627), SBB/87/2024:4.2 (0.623)
- MiniLM + reranker (section only): HIT (RR 0.50) - SBB/87/2024:5.1 (4.288), **SBB/87/2024:9.3** (3.923), SBB/87/2024:9.1 (3.734)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **SBB/87/2024:4.1** (7.263), **SBB/88/2024:4.1** (5.483), **SBB/88/2024:4.2** (5.208)
- Hybrid (RRF): HIT (RR 0.33) - SBB/87/2024:6.1 (0.032), SBB/88/2024:6.1 (0.032), **SBB/87/2024:9.3** (0.030)

### q17 (technical): connected counterparties
Correct: SBB/87/2024:2.6-2.9, SBB/87/2024:4.1, SBB/87/2024:7.1, SBB/87/2024:7.10, SBB/87/2024:7.2, SBB/87/2024:7.3, SBB/87/2024:7.4, SBB/87/2024:7.5, SBB/87/2024:7.6, SBB/87/2024:7.7, SBB/87/2024:7.8-7.8.3, SBB/87/2024:7.8.4-7.8.7, SBB/87/2024:7.9

- TF-IDF: HIT (RR 1.00) - **SBB/87/2024:7.3** (0.522), SBB/87/2024:1 (0.401), **SBB/87/2024:7.7** (0.356)
- MiniLM: HIT (RR 1.00) - **SBB/87/2024:7.2** (0.685), **SBB/87/2024:7.3** (0.616), SBB/87/2024:1 (0.593)
- TF-IDF (with headers): HIT (RR 1.00) - **SBB/87/2024:7.3** (0.641), **SBB/87/2024:7.7** (0.500), **SBB/87/2024:7.1** (0.465)
- MiniLM (with headers): HIT (RR 1.00) - **SBB/87/2024:7.2** (0.637), **SBB/87/2024:7.3** (0.623), **SBB/87/2024:7.4** (0.598)
- MiniLM + reranker (section only): HIT (RR 1.00) - **SBB/87/2024:7.2** (7.686), **SBB/87/2024:7.10** (5.939), **SBB/87/2024:7.3** (5.787)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **SBB/87/2024:7.2** (7.492), **SBB/87/2024:7.10** (6.824), **SBB/87/2024:7.9** (6.749)
- Hybrid (RRF): HIT (RR 1.00) - **SBB/87/2024:7.3** (0.033), **SBB/87/2024:7.2** (0.032), SBB/87/2024:1 (0.032)

### q18 (technical): foreign currency position reporting to NBE
Correct: SBB/96/2025:12.2, SBB/96/2025:9.1, SBB/96/2025:9.2, SBB/96/2025:A1:p1, SBB/96/2025:A1:p2

- TF-IDF: HIT (RR 1.00) - **SBB/96/2025:A1:p2** (0.372), SBB/96/2025:6.1.2#1 (0.355), SBB/96/2025:6.1-6.1.1 (0.289)
- MiniLM: HIT (RR 0.33) - FXD/01/2024:5.2 (0.721), FXD/01/2024:23.2 (0.707), **SBB/96/2025:9.1** (0.696)
- TF-IDF (with headers): HIT (RR 1.00) - **SBB/96/2025:A1:p2** (0.388), SBB/96/2025:6.1.2#1 (0.358), FXD/01/2024:23.2 (0.306)
- MiniLM (with headers): MISS (RR 0.00) - FXD/01/2024:23.2 (0.715), FXD/01/2024:5.2 (0.682), FXD/01/2024:4.2 (0.673)
- MiniLM + reranker (section only): MISS (RR 0.00) - FXD/01/2024:5.2 (4.513), FXD/01/2024:23.2 (3.997), FXD/01/2024:part5 (2.866)
- MiniLM + reranker (with headers): HIT (RR 0.33) - FXD/01/2024:23.2 (4.431), FXD/01/2024:5.2 (4.222), **SBB/96/2025:9.1** (2.129)
- Hybrid (RRF): MISS (RR 0.00) - FXD/01/2024:23.2 (0.032), SBB/96/2025:6.1.2#1 (0.030), SBB/96/2025:2.6-2.10 (0.029)

### q19 (technical): penalty for exceeding the limit
Correct: FIS/03/2020:8, SBB/96/2025:12.1, SBB/96/2025:12.3, SBB/96/2025:8.3

- TF-IDF: HIT (RR 1.00) - **FIS/03/2020:8** (0.460), SBB/96/2025:8.1 (0.256), SBB/88/2024:4.3 (0.183)
- MiniLM: HIT (RR 1.00) - **FIS/03/2020:8** (0.606), **SBB/96/2025:12.1** (0.516), SBB/87/2024:5.4 (0.480)
- TF-IDF (with headers): HIT (RR 1.00) - **FIS/03/2020:8** (0.542), SBB/96/2025:8.1 (0.180), FIS/03/2020:4.3 (0.165)
- MiniLM (with headers): HIT (RR 1.00) - **FIS/03/2020:8** (0.622), **SBB/96/2025:12.1** (0.460), SBB/96/2025:12.2 (0.416)
- MiniLM + reranker (section only): HIT (RR 1.00) - **FIS/03/2020:8** (6.544), SBB/96/2025:8.1 (0.494), **SBB/96/2025:8.3** (-3.210)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **FIS/03/2020:8** (6.680), SBB/96/2025:8.1 (-2.906), **SBB/96/2025:8.3** (-5.402)
- Hybrid (RRF): HIT (RR 1.00) - **FIS/03/2020:8** (0.033), FIS/03/2020:4.3 (0.030), SBB/88/2024:4.3 (0.029)

### q20 (technical): who counts as a related party
Correct: SBB/88/2024:12, SBB/88/2024:2.10-2.11, SBB/88/2024:2.5-2.8

- TF-IDF: MISS (RR 0.00) - SBB/88/2024:10.4 (0.461), SBB/88/2024:1 (0.345), SBB/88/2024:7.1 (0.328)
- MiniLM: HIT (RR 1.00) - **SBB/88/2024:2.10-2.11** (0.516), SBB/88/2024:10.2 (0.468), SBB/88/2024:1 (0.420)
- TF-IDF (with headers): MISS (RR 0.00) - SBB/88/2024:10.4 (0.541), SBB/88/2024:10.2 (0.494), SBB/88/2024:11.1 (0.456)
- MiniLM (with headers): HIT (RR 1.00) - **SBB/88/2024:2.10-2.11** (0.530), SBB/88/2024:10.2 (0.443), **SBB/88/2024:12** (0.437)
- MiniLM + reranker (section only): HIT (RR 1.00) - **SBB/88/2024:2.10-2.11** (3.916), **SBB/88/2024:12** (2.917), SBB/88/2024:10.4 (0.897)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **SBB/88/2024:2.10-2.11** (4.143), **SBB/88/2024:12** (3.569), SBB/88/2024:13.1 (1.690)
- Hybrid (RRF): MISS (RR 0.00) - SBB/88/2024:1 (0.032), SBB/88/2024:10.4 (0.032), SBB/88/2024:10.2 (0.032)

### q21 (technical): are loan interest rates set by nbe or by the banks
Correct: NBE/INT/13/2026:4.1, NBE/INT/13/2026:4.2, NBE/INT/13/2026:4.3, NBE/INT/13/2026:4.5, NBE/INT/13/2026:4.6, NBE/INT/13/2026:4.7

- TF-IDF: HIT (RR 1.00) - **NBE/INT/13/2026:4.6** (0.380), NBE/INT/13/2026:3.8 (0.319), NBE/INT/13/2026:3.1 (0.286)
- MiniLM: HIT (RR 0.50) - NBE/INT/13/2026:1 (0.633), **NBE/INT/13/2026:4.7** (0.604), NBE/INT/13/2026:preamble:p1 (0.603)
- TF-IDF (with headers): HIT (RR 1.00) - **NBE/INT/13/2026:4.6** (0.515), NBE/INT/13/2026:3.8 (0.464), NBE/INT/13/2026:3.1 (0.441)
- MiniLM (with headers): HIT (RR 1.00) - **NBE/INT/13/2026:4.3** (0.797), **NBE/INT/13/2026:4.1** (0.791), **NBE/INT/13/2026:4.6** (0.787)
- MiniLM + reranker (section only): HIT (RR 1.00) - **NBE/INT/13/2026:4.7** (3.148), NBE/INT/13/2026:preamble:p1 (3.049), FXD/01/2024:5.3 (2.409)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **NBE/INT/13/2026:4.6** (7.804), **NBE/INT/13/2026:4.7** (7.790), **NBE/INT/13/2026:4.1** (7.452)
- Hybrid (RRF): HIT (RR 1.00) - **NBE/INT/13/2026:4.6** (0.032), NBE/INT/13/2026:1 (0.032), **NBE/INT/13/2026:4.7** (0.031)

### q22 (technical): advance payment for imports
Correct: FXD/01/2024:A2:1.3, FXD/01/2024:A2:1.4.3

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:8.2 (0.442), FXD/01/2024:A1:1.3.3#1 (0.419), FXD/01/2024:A1:1.4 (0.289)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:A2:1.4.3** (0.628), FXD/01/2024:A1:1.3.3#1 (0.616), FXD/01/2024:A1:1.4 (0.603)
- TF-IDF (with headers): MISS (RR 0.00) - FXD/01/2024:A1:1.3.3#1 (0.425), FXD/01/2024:8.2 (0.418), FXD/01/2024:A1:1.4 (0.313)
- MiniLM (with headers): HIT (RR 0.50) - FXD/01/2024:A1:1.4 (0.611), **FXD/01/2024:A2:1.4.3** (0.606), FXD/01/2024:A1:1.3.3#1 (0.593)
- MiniLM + reranker (section only): HIT (RR 1.00) - **FXD/01/2024:A2:1.4.3** (6.898), FXD/01/2024:A1:1.3.3#1 (6.127), **FXD/01/2024:A2:1.3** (5.726)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **FXD/01/2024:A2:1.4.3** (6.921), FXD/01/2024:A1:1.3.3#1 (5.994), **FXD/01/2024:A2:1.3** (5.357)
- Hybrid (RRF): HIT (RR 0.50) - FXD/01/2024:A1:1.3.3#1 (0.032), **FXD/01/2024:A2:1.4.3** (0.032), FXD/01/2024:A1:1.4 (0.032)

### q23 (technical): franco valuta imports
Correct: FXD/01/2024:2.41-2.45, FXD/01/2024:8.1, FXD/01/2024:A2:1.2

- TF-IDF: HIT (RR 1.00) - **FXD/01/2024:8.1** (0.252), FXD/01/2024:8.2 (0.249), **FXD/01/2024:2.41-2.45** (0.149)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:2.41-2.45** (0.418), **FXD/01/2024:8.1** (0.393), **FXD/01/2024:A2:1.2** (0.347)
- TF-IDF (with headers): HIT (RR 1.00) - **FXD/01/2024:8.1** (0.242), FXD/01/2024:8.2 (0.230), **FXD/01/2024:2.41-2.45** (0.151)
- MiniLM (with headers): HIT (RR 1.00) - **FXD/01/2024:2.41-2.45** (0.380), **FXD/01/2024:8.1** (0.356), FXD/01/2024:A6:1.1-1.1.1#1 (0.321)
- MiniLM + reranker (section only): HIT (RR 1.00) - **FXD/01/2024:2.41-2.45** (4.884), **FXD/01/2024:8.1** (4.465), FXD/01/2024:A1:1.6#3 (-7.887)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **FXD/01/2024:2.41-2.45** (4.471), **FXD/01/2024:8.1** (4.097), FXD/01/2024:A1:1.6#3 (-7.905)
- Hybrid (RRF): HIT (RR 1.00) - **FXD/01/2024:8.1** (0.033), **FXD/01/2024:2.41-2.45** (0.032), FXD/01/2024:8.2 (0.031)

### q24 (technical): withdrawal limit for companies vs individuals
Correct: FIS/03/2020:4.2

- TF-IDF: MISS (RR 0.00) - FIS/03/2020:8 (0.348), FIS/03/2020:4.3 (0.301), FXD/01/2024:14.1 (0.286)
- MiniLM: HIT (RR 1.00) - **FIS/03/2020:4.2** (0.615), FIS/03/2020:4.3 (0.548), FIS/03/2020:8 (0.523)
- TF-IDF (with headers): MISS (RR 0.00) - FIS/03/2020:4.3 (0.362), FIS/03/2020:8 (0.347), FIS/03/2020:1 (0.302)
- MiniLM (with headers): HIT (RR 1.00) - **FIS/03/2020:4.2** (0.592), FIS/03/2020:4.3 (0.554), FIS/03/2020:4.1 (0.539)
- MiniLM + reranker (section only): HIT (RR 1.00) - **FIS/03/2020:4.2** (1.716), FIS/03/2020:5.1 (-0.620), FIS/03/2020:4.3 (-0.709)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **FIS/03/2020:4.2** (1.530), FIS/03/2020:5.1 (0.033), FIS/03/2020:4.4 (-0.138)
- Hybrid (RRF): MISS (RR 0.00) - FIS/03/2020:8 (0.032), FIS/03/2020:4.3 (0.032), FIS/03/2020:5.1 (0.031)

### n01 (exact): minimum provision for loans classified as doubtful
Correct: SBB/90/2024:7.3, SBB/90/2024:7.5, SBB/90/2024:7.6, SBB/90/2024:7.7

- TF-IDF: HIT (RR 1.00) - **SBB/90/2024:7.3** (0.453), SBB/90/2024:9.1 (0.263), **SBB/90/2024:7.5** (0.227)
- MiniLM: HIT (RR 1.00) - **SBB/90/2024:7.7** (0.633), **SBB/90/2024:7.3** (0.600), SBB/90/2024:5.5 (0.597)
- TF-IDF (with headers): HIT (RR 1.00) - **SBB/90/2024:7.3** (0.439), **SBB/90/2024:7.5** (0.214), SBB/90/2024:9.1 (0.208)
- MiniLM (with headers): HIT (RR 1.00) - **SBB/90/2024:7.7** (0.593), **SBB/90/2024:7.3** (0.572), SBB/90/2024:7.4 (0.561)
- MiniLM + reranker (section only): HIT (RR 1.00) - **SBB/90/2024:7.3** (7.343), SBB/90/2024:6.1.4 (5.324), **SBB/90/2024:7.5** (3.572)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **SBB/90/2024:7.3** (6.770), SBB/90/2024:6.1.4 (6.140), **SBB/90/2024:7.6** (2.782)
- Hybrid (RRF): HIT (RR 1.00) - **SBB/90/2024:7.3** (0.033), **SBB/90/2024:7.5** (0.032), **SBB/90/2024:7.7** (0.031)

### n02 (paraphrase): im 3 months behind on my car loan, does the bank count it as a bad loan now
Correct: SBB/90/2024:2.11-2.11.4, SBB/90/2024:2.27-2.27.4, SBB/90/2024:2.8-2.10, SBB/90/2024:6.1.2, SBB/90/2024:6.1.3

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:17.3 (0.233), FXD/01/2024:17.6 (0.219), FXD/01/2024:17.2-17.2.1 (0.210)
- MiniLM: MISS (RR 0.00) - SBB/90/2024:6.1.5 (0.495), SBB/90/2024:4.5 (0.487), NBE/INT/13/2026:4.9 (0.469)
- TF-IDF (with headers): MISS (RR 0.00) - FXD/01/2024:17.3 (0.235), FXD/01/2024:17.6 (0.223), FXD/01/2024:17.2-17.2.1 (0.212)
- MiniLM (with headers): MISS (RR 0.00) - SBB/90/2024:6.1.5 (0.452), SBB/90/2024:4.5 (0.435), NBE/INT/13/2026:4.9 (0.424)
- MiniLM + reranker (section only): MISS (RR 0.00) - SBB/90/2024:6.1.5 (-9.304), SBB/90/2024:5.5 (-9.659), SBB/90/2024:2.27.5-2.28 (-9.698)
- MiniLM + reranker (with headers): MISS (RR 0.00) - SBB/90/2024:6.1.5 (-10.126), SBB/90/2024:6.1.4 (-10.188), SBB/90/2024:5.3 (-10.226)
- Hybrid (RRF): MISS (RR 0.00) - SBB/90/2024:2.21-2.24 (0.030), SBB/87/2024:4.3 (0.029), SBB/90/2024:5.5 (0.028)

### n03 (technical): can a restructured loan go back to performing
Correct: SBB/90/2024:5.3, SBB/90/2024:6.1.7#1, SBB/90/2024:6.1.7#2

- TF-IDF: HIT (RR 0.50) - SBB/90/2024:F3:p2 (0.331), **SBB/90/2024:6.1.7#2** (0.237), SBB/90/2024:F3:p1 (0.198)
- MiniLM: HIT (RR 1.00) - **SBB/90/2024:6.1.7#1** (0.510), SBB/90/2024:F2:p2 (0.509), SBB/90/2024:A1:2.2#2 (0.471)
- TF-IDF (with headers): HIT (RR 0.50) - SBB/90/2024:F3:p2 (0.340), **SBB/90/2024:6.1.7#2** (0.242), SBB/90/2024:F3:p1 (0.221)
- MiniLM (with headers): HIT (RR 1.00) - **SBB/90/2024:6.1.7#1** (0.479), SBB/90/2024:A1:2.2#2 (0.474), SBB/90/2024:F3:p1 (0.463)
- MiniLM + reranker (section only): HIT (RR 1.00) - **SBB/90/2024:6.1.7#2** (2.871), SBB/90/2024:5.4 (-0.668), **SBB/90/2024:6.1.7#1** (-0.853)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **SBB/90/2024:6.1.7#2** (2.161), SBB/90/2024:5.4 (-1.117), **SBB/90/2024:5.3** (-1.653)
- Hybrid (RRF): HIT (RR 1.00) - **SBB/90/2024:6.1.7#2** (0.032), SBB/90/2024:F3:p1 (0.032), SBB/90/2024:F2:p2 (0.030)

### n04 (technical): can collateral be deducted from the exposure amount
Correct: SBB/87/2024:6.3, SBB/88/2024:6.3, SBB/90/2024:7.6, SBB/90/2024:7.7, SBB/90/2024:8.2, SBB/90/2024:9.3

- TF-IDF: HIT (RR 1.00) - **SBB/90/2024:8.2** (0.412), SBB/87/2024:A1:p1 (0.205), SBB/88/2024:A1:p1 (0.205)
- MiniLM: HIT (RR 1.00) - **SBB/90/2024:8.2** (0.668), **SBB/90/2024:7.6** (0.651), SBB/90/2024:2.27-2.27.4 (0.645)
- TF-IDF (with headers): HIT (RR 1.00) - **SBB/90/2024:8.2** (0.346), SBB/90/2024:9.1 (0.189), SBB/87/2024:A1:p1 (0.181)
- MiniLM (with headers): HIT (RR 1.00) - **SBB/90/2024:7.6** (0.633), SBB/90/2024:2.27-2.27.4 (0.609), SBB/90/2024:6.1.6 (0.590)
- MiniLM + reranker (section only): HIT (RR 1.00) - **SBB/90/2024:8.2** (6.700), **SBB/87/2024:6.3** (3.232), **SBB/88/2024:6.3** (2.787)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **SBB/90/2024:8.2** (5.434), **SBB/87/2024:6.3** (2.769), **SBB/88/2024:6.3** (2.026)
- Hybrid (RRF): HIT (RR 1.00) - **SBB/90/2024:8.2** (0.033), **SBB/88/2024:6.3** (0.030), **SBB/87/2024:6.3** (0.030)

### n05 (exact): eligibility requirements for a microinsurance agent license
Correct: SMIB/4/2026:4.2-4.2.7, SMIB/4/2026:4.2.8, SMIB/4/2026:4.3, SMIB/4/2026:4.4, SMIB/4/2026:4.5, SMIB/4/2026:6.5, SMIB/4/2026:7.1, SMIB/4/2026:7.2

- TF-IDF: MISS (RR 0.00) - SMIB/4/2026:4.8 (0.488), SMIB/4/2026:4.1-4.1.3 (0.419), SMIB/4/2026:4.1.4-4.1.6 (0.405)
- MiniLM: HIT (RR 1.00) - **SMIB/4/2026:4.5** (0.769), SMIB/4/2026:7.6 (0.739), SMIB/4/2026:17.1 (0.730)
- TF-IDF (with headers): MISS (RR 0.00) - SMIB/4/2026:4.8 (0.495), SMIB/4/2026:4.1-4.1.3 (0.425), SMIB/4/2026:4.1.4-4.1.6 (0.420)
- MiniLM (with headers): HIT (RR 1.00) - **SMIB/4/2026:4.5** (0.709), **SMIB/4/2026:4.4** (0.689), SMIB/4/2026:4.1.4-4.1.6 (0.685)
- MiniLM + reranker (section only): HIT (RR 1.00) - **SMIB/4/2026:4.3** (9.495), **SMIB/4/2026:4.2-4.2.7** (8.932), SMIB/4/2026:4.1-4.1.3 (8.787)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **SMIB/4/2026:4.3** (9.671), SMIB/4/2026:4.1-4.1.3 (8.732), **SMIB/4/2026:4.2-4.2.7** (8.682)
- Hybrid (RRF): HIT (RR 1.00) - **SMIB/4/2026:4.4** (0.031), SMIB/4/2026:4.1-4.1.3 (0.031), SMIB/4/2026:6.1 (0.030)

### n06 (paraphrase): i have a small shop in my village, can i sell insurence for an insurance company
Correct: SMIB/4/2026:4.1-4.1.3, SMIB/4/2026:4.1.4-4.1.6, SMIB/4/2026:4.3, SMIB/4/2026:4.5, SMIB/4/2026:7.2, SMIB/4/2026:8.1

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:A3:7 (0.200), FXD/01/2024:A1:1.6#1 (0.161), FXD/01/2024:15.2 (0.133)
- MiniLM: HIT (RR 1.00) - **SMIB/4/2026:4.5** (0.463), **SMIB/4/2026:4.3** (0.428), SMIB/4/2026:preamble:p1 (0.427)
- TF-IDF (with headers): MISS (RR 0.00) - FXD/01/2024:A3:7 (0.200), SMIB/4/2026:17.1 (0.164), FXD/01/2024:A1:1.6#1 (0.160)
- MiniLM (with headers): HIT (RR 1.00) - **SMIB/4/2026:4.3** (0.429), SMIB/4/2026:S2:p5 (0.424), **SMIB/4/2026:4.5** (0.423)
- MiniLM + reranker (section only): MISS (RR 0.00) - SMIB/4/2026:6.5 (-9.613), FXD/01/2024:A3:7 (-10.210), SMIB/4/2026:17.1 (-10.330)
- MiniLM + reranker (with headers): MISS (RR 0.00) - FXD/01/2024:A3:7 (-10.432), SMIB/4/2026:6.5 (-10.752), FXD/01/2024:A2:1.4.1#2 (-10.861)
- Hybrid (RRF): HIT (RR 0.50) - FXD/01/2024:A3:7 (0.032), **SMIB/4/2026:4.3** (0.031), SMIB/4/2026:17.1 (0.029)

### n07 (paraphrase): the agent took my premium money but the insurer says it never recieved it
Correct: SMIB/4/2026:10.1, SMIB/4/2026:10.4, SMIB/4/2026:10.5, SMIB/4/2026:15.3

- TF-IDF: HIT (RR 1.00) - **SMIB/4/2026:10.4** (0.167), **SMIB/4/2026:10.5** (0.165), SMIB/4/2026:6.4 (0.162)
- MiniLM: HIT (RR 1.00) - **SMIB/4/2026:10.4** (0.622), **SMIB/4/2026:10.5** (0.591), **SMIB/4/2026:10.1** (0.536)
- TF-IDF (with headers): HIT (RR 0.50) - FXD/01/2024:A3:7 (0.178), **SMIB/4/2026:10.4** (0.176), **SMIB/4/2026:10.5** (0.170)
- MiniLM (with headers): HIT (RR 1.00) - **SMIB/4/2026:10.5** (0.498), **SMIB/4/2026:10.4** (0.476), SMIB/4/2026:15.4 (0.427)
- MiniLM + reranker (section only): HIT (RR 1.00) - **SMIB/4/2026:10.4** (-1.942), **SMIB/4/2026:10.5** (-3.747), SMIB/4/2026:11.2 (-6.050)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **SMIB/4/2026:10.4** (-3.926), **SMIB/4/2026:10.5** (-5.306), FXD/01/2024:A3:7 (-6.241)
- Hybrid (RRF): HIT (RR 1.00) - **SMIB/4/2026:10.4** (0.033), **SMIB/4/2026:10.5** (0.032), **SMIB/4/2026:15.3** (0.030)

### n08 (technical): tied agent rule, can one agent work for more than one insurer
Correct: SMIB/4/2026:13.2, SMIB/4/2026:4.8, SMIB/4/2026:6.2, SMIB/4/2026:6.3, SMIB/4/2026:6.4, SMIB/4/2026:8.1

- TF-IDF: HIT (RR 1.00) - **SMIB/4/2026:13.2** (0.363), SMIB/4/2026:4.9 (0.238), SMIB/4/2026:4.1.4-4.1.6 (0.217)
- MiniLM: HIT (RR 1.00) - **SMIB/4/2026:6.2** (0.603), SMIB/4/2026:9.1 (0.551), SMIB/4/2026:10.1 (0.548)
- TF-IDF (with headers): HIT (RR 1.00) - **SMIB/4/2026:13.2** (0.277), SMIB/4/2026:4.9 (0.213), FXD/01/2024:2.60-2.64 (0.207)
- MiniLM (with headers): MISS (RR 0.00) - SMIB/4/2026:17.3 (0.464), SMIB/4/2026:17.4 (0.441), SMIB/4/2026:4.1.4-4.1.6 (0.418)
- MiniLM + reranker (section only): HIT (RR 1.00) - **SMIB/4/2026:13.2** (-0.604), **SMIB/4/2026:6.2** (-5.814), SMIB/4/2026:8.3 (-5.972)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **SMIB/4/2026:13.2** (-2.582), **SMIB/4/2026:6.2** (-6.755), SMIB/4/2026:17.1 (-7.495)
- Hybrid (RRF): HIT (RR 1.00) - **SMIB/4/2026:8.1** (0.031), **SMIB/4/2026:13.2** (0.030), SMIB/4/2026:6.1 (0.029)

### n09 (paraphrase): need to pay for a house in cash, can the bank let me withdraw more than the limit
Correct: FIS/03/2020:5.1, FIS/03/2020:5.2, FIS/03/2020:5.3

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:22.4 (0.177), FIS/03/2020:8 (0.165), SBB/88/2024:6.3 (0.165)
- MiniLM: HIT (RR 1.00) - **FIS/03/2020:5.1** (0.573), FIS/03/2020:4.3 (0.545), **FIS/03/2020:5.2** (0.539)
- TF-IDF (with headers): MISS (RR 0.00) - FXD/01/2024:22.4 (0.178), FIS/03/2020:4.3 (0.172), FIS/03/2020:4.4 (0.168)
- MiniLM (with headers): HIT (RR 1.00) - **FIS/03/2020:5.1** (0.606), FIS/03/2020:4.3 (0.605), **FIS/03/2020:5.2** (0.574)
- MiniLM + reranker (section only): HIT (RR 1.00) - **FIS/03/2020:5.2** (-0.520), **FIS/03/2020:5.1** (-1.292), FIS/03/2020:4.3 (-1.298)
- MiniLM + reranker (with headers): HIT (RR 0.33) - FIS/03/2020:4.3 (-2.279), FIS/03/2020:4.4 (-2.544), **FIS/03/2020:5.2** (-2.680)
- Hybrid (RRF): HIT (RR 0.33) - FIS/03/2020:8 (0.031), FIS/03/2020:4.3 (0.031), **FIS/03/2020:5.2** (0.031)

### n10 (exact): related party transactions on arm's length terms
Correct: SBB/88/2024:5, SBB/88/2024:9.4

- TF-IDF: HIT (RR 1.00) - **SBB/88/2024:9.4** (0.377), SBB/88/2024:10.4 (0.288), SBB/88/2024:preamble:p1 (0.279)
- MiniLM: HIT (RR 1.00) - **SBB/88/2024:9.4** (0.577), SBB/88/2024:7.1 (0.440), SBB/88/2024:preamble:p1 (0.435)
- TF-IDF (with headers): HIT (RR 1.00) - **SBB/88/2024:5** (0.406), **SBB/88/2024:9.4** (0.369), SBB/88/2024:10.4 (0.338)
- MiniLM (with headers): HIT (RR 1.00) - **SBB/88/2024:5** (0.682), **SBB/88/2024:9.4** (0.545), SBB/88/2024:10.4 (0.481)
- MiniLM + reranker (section only): HIT (RR 1.00) - **SBB/88/2024:9.4** (6.159), SBB/88/2024:preamble:p1 (4.800), SBB/88/2024:7.1 (-1.477)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **SBB/88/2024:5** (8.339), **SBB/88/2024:9.4** (6.277), SBB/88/2024:preamble:p1 (5.661)
- Hybrid (RRF): HIT (RR 1.00) - **SBB/88/2024:9.4** (0.033), SBB/88/2024:7.1 (0.032), SBB/88/2024:10.4 (0.032)

### n11 (paraphrase): can bank employees get loans cheaper than regular customers
Correct: SBB/88/2024:5

- TF-IDF: MISS (RR 0.00) - FXD/01/2024:14.7 (0.164), FXD/01/2024:A4:8 (0.154), SBB/90/2024:4.3-4.3.1 (0.148)
- MiniLM: MISS (RR 0.00) - SBB/90/2024:A1:2.1#2 (0.474), SBB/90/2024:5.5 (0.447), SBB/87/2024:4.3 (0.446)
- TF-IDF (with headers): MISS (RR 0.00) - FXD/01/2024:A4:8 (0.148), SBB/90/2024:4.3-4.3.1 (0.140), FXD/01/2024:A3:8.3 (0.140)
- MiniLM (with headers): MISS (RR 0.00) - SBB/90/2024:A1:2.1#2 (0.425), SBB/90/2024:2.16-2.20 (0.414), SBB/90/2024:4.3-4.3.1 (0.371)
- MiniLM + reranker (section only): MISS (RR 0.00) - SBB/90/2024:4.3-4.3.1 (-8.424), SBB/87/2024:4.3 (-9.018), NBE/INT/13/2026:4.1 (-9.452)
- MiniLM + reranker (with headers): MISS (RR 0.00) - SBB/90/2024:4.3-4.3.1 (-9.050), SBB/90/2024:A1:2.1#2 (-10.012), SBB/88/2024:preamble:p1 (-10.137)
- Hybrid (RRF): MISS (RR 0.00) - SBB/90/2024:4.3-4.3.1 (0.030), SBB/90/2024:5.5 (0.029), NBE/INT/13/2026:4.1 (0.029)

### n12 (technical): interest on fx deposits
Correct: FXD/01/2024:14.3, FXD/01/2024:14.6

- TF-IDF: MISS (RR 0.00) - NBE/INT/13/2026:3.8 (0.223), SBB/90/2024:2.26 (0.163), FXD/01/2024:2.19-2.23 (0.146)
- MiniLM: MISS (RR 0.00) - FXD/01/2024:2.37-2.40 (0.516), FXD/01/2024:12.3.3#1 (0.496), FXD/01/2024:A4:9.2#1 (0.492)
- TF-IDF (with headers): MISS (RR 0.00) - NBE/INT/13/2026:3.8 (0.255), NBE/INT/13/2026:3.2 (0.185), NBE/INT/13/2026:3.3 (0.175)
- MiniLM (with headers): MISS (RR 0.00) - FXD/01/2024:A5:2.2 (0.567), FXD/01/2024:A5:2.3 (0.563), FXD/01/2024:22.2 (0.548)
- MiniLM + reranker (section only): MISS (RR 0.00) - FXD/01/2024:6.4 (-4.688), FXD/01/2024:23.1 (-5.330), NBE/INT/13/2026:3.1 (-6.924)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **FXD/01/2024:14.3** (-1.191), FXD/01/2024:A5:2.3 (-1.486), FXD/01/2024:14.7 (-2.251)
- Hybrid (RRF): MISS (RR 0.00) - SBB/96/2025:A1:p1 (0.031), FXD/01/2024:10.1 (0.029), FXD/01/2024:10.2 (0.028)

### n13 (exact): which exposures are exempt from the large exposure limit
Correct: SBB/87/2024:5.1, SBB/87/2024:5.2, SBB/87/2024:5.3, SBB/87/2024:5.4

- TF-IDF: HIT (RR 1.00) - **SBB/87/2024:5.1** (0.255), SMIB/4/2026:6.4 (0.249), SBB/87/2024:9.1 (0.221)
- MiniLM: HIT (RR 1.00) - **SBB/87/2024:5.2** (0.497), **SBB/87/2024:5.1** (0.489), SBB/90/2024:16 (0.484)
- TF-IDF (with headers): HIT (RR 0.50) - SBB/87/2024:6.1 (0.270), **SBB/87/2024:5.1** (0.263), SBB/87/2024:9.2 (0.262)
- MiniLM (with headers): MISS (RR 0.00) - SBB/87/2024:6.1 (0.630), SBB/87/2024:4.1 (0.618), SBB/87/2024:9.2 (0.590)
- MiniLM + reranker (section only): HIT (RR 1.00) - **SBB/87/2024:5.1** (9.015), SBB/87/2024:9.3 (1.581), SBB/87/2024:9.1 (0.424)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **SBB/87/2024:5.1** (9.435), **SBB/87/2024:5.2** (6.208), **SBB/87/2024:5.3** (5.739)
- Hybrid (RRF): HIT (RR 1.00) - **SBB/87/2024:5.1** (0.033), SBB/90/2024:2.27-2.27.4 (0.031), SBB/90/2024:6.1-6.1.1 (0.030)

### n14 (technical): what happens if the NOP limit is breached
Correct: SBB/96/2025:11, SBB/96/2025:12.1, SBB/96/2025:12.3, SBB/96/2025:8.1, SBB/96/2025:8.2, SBB/96/2025:8.3

- TF-IDF: MISS (RR 0.00) - SBB/90/2024:2.11-2.11.4 (0.169), SBB/88/2024:4.3 (0.149), FIS/03/2020:8 (0.129)
- MiniLM: MISS (RR 0.00) - SBB/87/2024:5.4 (0.516), SBB/87/2024:4.2 (0.466), SBB/88/2024:4.3 (0.464)
- TF-IDF (with headers): MISS (RR 0.00) - SBB/90/2024:2.11-2.11.4 (0.163), FIS/03/2020:8 (0.127), FIS/03/2020:4.3 (0.122)
- MiniLM (with headers): MISS (RR 0.00) - SBB/87/2024:5.4 (0.432), SBB/88/2024:4.3 (0.416), FIS/03/2020:6 (0.389)
- MiniLM + reranker (section only): MISS (RR 0.00) - SBB/87/2024:5.4 (1.396), SBB/88/2024:4.3 (-1.677), SBB/87/2024:4.2 (-1.775)
- MiniLM + reranker (with headers): MISS (RR 0.00) - SBB/87/2024:5.4 (-0.282), SBB/88/2024:4.3 (-3.096), SBB/90/2024:2.11-2.11.4 (-4.086)
- Hybrid (RRF): MISS (RR 0.00) - SBB/88/2024:4.3 (0.032), SBB/87/2024:4.2 (0.030), FIS/03/2020:4.3 (0.030)

### n15 (exact): approval of external loans and suppliers credit
Correct: FXD/01/2024:17.1, FXD/01/2024:17.2-17.2.1, FXD/01/2024:17.2.2, FXD/01/2024:17.2.3, FXD/01/2024:17.2.4, FXD/01/2024:17.2.5, FXD/01/2024:17.3, FXD/01/2024:17.4, FXD/01/2024:18.1, FXD/01/2024:18.2-18.2.3, FXD/01/2024:18.2.4, FXD/01/2024:18.3, FXD/01/2024:18.4, FXD/01/2024:A2:1.5.5-1.5.8, FXD/01/2024:A2:1.9

- TF-IDF: HIT (RR 1.00) - **FXD/01/2024:17.3** (0.419), **FXD/01/2024:A2:1.9** (0.365), FXD/01/2024:A2:1.10 (0.316)
- MiniLM: HIT (RR 1.00) - **FXD/01/2024:17.3** (0.743), **FXD/01/2024:17.2.3** (0.702), **FXD/01/2024:17.2.2** (0.692)
- TF-IDF (with headers): HIT (RR 1.00) - **FXD/01/2024:17.3** (0.423), **FXD/01/2024:A2:1.9** (0.337), **FXD/01/2024:17.2.3** (0.284)
- MiniLM (with headers): HIT (RR 1.00) - **FXD/01/2024:17.2.3** (0.691), **FXD/01/2024:17.3** (0.675), **FXD/01/2024:17.2.2** (0.654)
- MiniLM + reranker (section only): HIT (RR 1.00) - **FXD/01/2024:17.3** (8.947), **FXD/01/2024:17.2.2** (6.964), **FXD/01/2024:17.2.3** (6.746)
- MiniLM + reranker (with headers): HIT (RR 1.00) - **FXD/01/2024:17.3** (9.240), FXD/01/2024:17.6 (8.293), **FXD/01/2024:17.2.5** (7.791)
- Hybrid (RRF): HIT (RR 1.00) - **FXD/01/2024:17.3** (0.033), **FXD/01/2024:17.2.3** (0.032), **FXD/01/2024:17.2.2** (0.031)

### o05 (paraphrase): requirements to become an insurance agent
Correct: SMIB/4/2026:4.1-4.1.3, SMIB/4/2026:4.1.4-4.1.6, SMIB/4/2026:4.2-4.2.7, SMIB/4/2026:4.2.8, SMIB/4/2026:4.3, SMIB/4/2026:4.4, SMIB/4/2026:4.5, SMIB/4/2026:6.5, SMIB/4/2026:7.1, SMIB/4/2026:7.2, SMIB/4/2026:7.4

- TF-IDF: HIT (RR 0.33) - SMIB/4/2026:3 (0.246), FXD/01/2024:A3:7 (0.246), **SMIB/4/2026:4.1.4-4.1.6** (0.224)
- MiniLM: HIT (RR 0.33) - SMIB/4/2026:17.2 (0.633), SMIB/4/2026:17.1 (0.582), **SMIB/4/2026:7.4** (0.567)
- TF-IDF (with headers): MISS (RR 0.00) - SMIB/4/2026:17.2 (0.265), FXD/01/2024:A3:7 (0.262), SMIB/4/2026:17.1 (0.254)
- MiniLM (with headers): HIT (RR 1.00) - **SMIB/4/2026:4.5** (0.472), **SMIB/4/2026:4.3** (0.459), **SMIB/4/2026:4.1.4-4.1.6** (0.449)
- MiniLM + reranker (section only): HIT (RR 0.50) - SMIB/4/2026:17.2 (4.762), **SMIB/4/2026:4.3** (2.321), SMIB/4/2026:17.1 (1.866)
- MiniLM + reranker (with headers): HIT (RR 0.33) - SMIB/4/2026:17.2 (3.624), SMIB/4/2026:17.1 (1.998), **SMIB/4/2026:4.3** (1.753)
- Hybrid (RRF): HIT (RR 0.33) - SMIB/4/2026:17.2 (0.032), SMIB/4/2026:17.1 (0.031), **SMIB/4/2026:4.1.4-4.1.6** (0.030)
