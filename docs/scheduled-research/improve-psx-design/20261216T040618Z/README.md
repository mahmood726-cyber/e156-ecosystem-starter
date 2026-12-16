# Improve PSX design — vericiguat

Run: `20261216T040618Z`

## Outcome

No canonical scientific or presentation content was changed in this run. Edition 0.7 remained byte-identical while a versioned, public-safe 320 CSS-pixel layout audit harness was added beside the reconstruction. The harness is intended to make the narrow-layout check reproducible rather than relying on a manually resized desktop window.

The harness was compiled locally and its remote blob was verified. Its first GitHub Pages request returned HTTP 404 while deployment was pending, so this run does **not** claim that the 320-pixel render passed. The hold is explicit and must be rechecked after deployment.

## Public artefact

- [320 px audit harness](https://mahmood726-cyber.github.io/reconstructions/vericiguat/audits/20261216T040618Z/mobile-320.html)
- Published-branch source commit: [`bace4043bb576487cba1a83c8eec8130054432dc`](https://github.com/mahmood726-cyber/mahmood726-cyber.github.io/commit/bace4043bb576487cba1a83c8eec8130054432dc)
- Verified harness blob: `52d69564ccd068a51f4478dc35543dca59dd1fb7`

## Preserved state

- Canonical page: working edition 0.7.
- Canonical source commit before this run: `1a25794626184ecda764a0ddfc507d9e0e7c593a`.
- Scientific data, analytic choices and release gates: unchanged.
- Independent human scientific verification: pending.
- Search update: incomplete.
- No outreach or release action was taken.

## Checks

- Current live canonical page opened and exposed its source-to-value links, interactive controls, review queue and downloads.
- Harness JavaScript compilation: pass.
- Local and remote harness blob equality: pass.
- PubMed VICTOR source: reachable.
- Pooled publisher-version PDF at the University of Groningen: reachable and identified as a 13-page PDF.
- ClinicalTrials.gov web-crawler check: presented a browser verification interstitial; this is not recorded as a broken source.
- DOI redirects: not adjudicated by the available web checker.
- The initial checkpoint was mistakenly placed on `main`; repository metadata showed that the public site is built from the default `master` branch. The identical verified blob was then committed to `master` with an expected-head lease. This branch check should precede future deployment assertions.
- True 320-pixel deployed render: hold while the new `master` commit propagates to GitHub Pages.

See `persona-review.md`, `reusable-guidance.md` and `verification.json` in this directory.
