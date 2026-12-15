# Ulcerative colitis network analysis · working reconstruction

Recovered from inline research text. The original archive is unavailable. Run `python replay.py` beside `rows.csv` with NumPy and SciPy. The script is an adaptation. The estimates below refer to the earlier analysis.

Target DOI 10.3389/fmed.2026.2008823, He et al., published 14 Dec 2026. Original cutoff 4 Aug 2026; PROSPERO CRD420261471832 and Zenodo 23885941 remain inaccessible. Retrospective protocol v1 recorded 20:23:43 UTC on 15 Dec before v1 computations; v2 amendment recorded before new calculations. Known prior results: 21 league-table and 24 leave-one-out estimates matched conditional on tau²=0. No JAMA Network source accessed. All original Table 2 rows remain unverified; human review pending. Source: https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2026.2008823/full

Executed v2 results: both estimators tau²=0, Q=1.1310113398225088 df6 P=.9801551110903931, DL trace=12.912726755780238, REML boundary negative-log-likelihood derivative=4.661717626438483. 9/13 Table 5 scenarios: all 35 numeric triplets and one non-estimable contrast agree at two decimals. Primary lower GI vs placebo 2.5801046748201473 [1.427763819054178,4.662493925247853]; oral vs placebo 2.9333333333333327 [1.2943443827132317,6.647724175545635]; upper vs lower .3605836030262092 [.16301090098262452,.7976186499651444]; lower vs standard 1.8029896368107838 [.9669279656652303,3.3619584352497296]. Four scenarios still pending: clinical/steroid-free, clinical-only, Rossen week-12 alternative, three stricter joint endpoints. No AllMeta or netmeta run.

Source checks:
Crothers NCT02390726, https://link.springer.com/article/10.1186/s12876-021-01856-9, Methods clinical endpoints and Results clinical disease activity: week12 modified Mayo remission 2/6 versus 0/6, rather than review 2/6 versus 1/7. 15 randomized (7/8), 3 excluded before treatment, 12 treated (6/6). Clinical response is distinct (3/6 versus 1/6). Source-backed unresolved question, no substitution or accusation.
Gogokhia https://pmc.ncbi.nlm.nih.gov/articles/PMC12353604/ Table 2: total Mayo remission 3/9 vs 0/9; partial Mayo 3/9 vs 1/9; review 3/9 vs 1/10. Prior concern rechecked; partial alternative already in review.
Quraishi https://pmc.ncbi.nlm.nih.gov/articles/PMC13012878/ indexed original text agrees with 2/8 upper vs 6/12 lower, exact visit and full context pending.
Update candidate https://pubmed.ncbi.nlm.nih.gov/43034047/ 14 Nov 2026, NCT03948919, secondary report, n13/14; remission counts unavailable in abstract. Registry history https://clinicaltrials.gov/study/NCT03948919?a=10&tab=history displays no results posted; current results tab not retrieved. Do not infer results or duplicate trial.

On hold pending source verification, registration checks, screening, risk of bias and certainty assessment.

The archived adaptation ran for nine scenarios with NumPy 2.3.5 and SciPy 1.17.0. See [the console output](replay-output.txt). This checks computation only.
