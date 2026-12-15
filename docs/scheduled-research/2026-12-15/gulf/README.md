# Vericiguat · working preview 0.2

Open index.html offline or on GitHub Pages. AI-assisted retrospective reconstruction with human screening and extraction pending. See protocol.md and amendment.md. screening.csv is a partial working queue. The original review flow is separate. No personal data or reviewer decisions are included.

Run from this directory
```
python3 model.py > reproduced.json
python3 advanced.py > sensitivities.json
```
Compare to results.json and advanced.json with numerical tolerance. The former needs Python 3 only. For advanced.py use NumPy 2.3.5 and SciPy 1.17.0. Source CSV entries for Figures 3–6 are diagnostic reproductions with overlapping groups. No AllMeta execution. No clinical recommendations.

## Design review by perspective
These are simulated walkthroughs. No external panel or independent human review has occurred.

- Clinician. Separate first events from all deaths and quote the survival analysis beside the crude estimates. Keep recurrent admissions out of binary pooling.
- Statistician. Show influence, estimator and prior sensitivity with denominators intact. Limit three-study comparisons to exploratory work.
- Extractor. Keep original counts beside edits. Separate serum and clinical endpoints, safety and efficacy populations, doses and visits. Use the personal queue for corrections.
- Author. Preserve the original protocol, additions, unresolved discrepancies and reusable source files. A correction or update requires adjudication.
- Mobile reader. Use one-column source cards on narrow screens and direct section links. Test actual mobile devices before author release.
