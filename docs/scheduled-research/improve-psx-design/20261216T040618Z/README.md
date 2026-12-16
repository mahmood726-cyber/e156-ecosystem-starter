# Improve PSX design — vericiguat

Run: `20261216T040618Z`

## Outcome

No canonical scientific or presentation content was changed in this run. Edition 0.7 remained byte-identical while a versioned, public-safe 320 CSS-pixel layout audit harness was added beside the reconstruction. The harness is intended to make the narrow-layout check reproducible rather than relying on a manually resized desktop window.

The harness was compiled locally and its remote blob was verified. After Pages propagated, its 320-pixel iframe produced a 305-pixel content viewport because of the iframe scrollbar. The document width was also 305 pixels and no element overflowed. The first run raised one false touch-target warning because the harness classified an inline source citation as a control. That selector was narrowed and redeployed. The final live harness passed: no page-width overflow and all audited controls met 44×44 pixels.

## Public artefact

- [320 px audit harness](https://mahmood726-cyber.github.io/reconstructions/vericiguat/audits/20261216T040618Z/mobile-320.html)
- Published-branch source commit: [`1619d2d51cc84768be296ab1bf90c7b6f358607b`](https://github.com/mahmood726-cyber/mahmood726-cyber.github.io/commit/1619d2d51cc84768be296ab1bf90c7b6f358607b)
- Verified refined harness blob: `692213986a78734f1918ef6d675c9bf9a5bf6e98`

## Preserved state

- Canonical page: working edition 0.7.
- Canonical source commit before this run: `1a25794626184ecda764a0ddfc507d9e0e7c593a`.
- Scientific data, analytic choices and release gates: unchanged.
- Independent human scientific verification: pending.
- Search update: incomplete.
- No outreach or release action was taken.

## Checks

- Current live canonical page opened and exposed its source-to-value links, interactive controls, review queue and downloads.
- Ten sequential Tab steps followed the expected first-screen order from source link, comparison link, four verification states and then the primary navigation.
- Changing the pooling method produced `RR 0.897 (0.816–0.985)` for fixed Mantel–Haenszel and restoring random effects returned `RR 0.897 (0.809–0.994)`.
- A live `inputs.csv` download produced 4,108 bytes and SHA-256 `55635e17bb52ba5ac99082267ac36d0206a7ffc0f7c048be5003fea1a2a9243d`; independent hashing matched the on-page receipt.
- Harness JavaScript compilation: pass.
- Local and remote harness blob equality: pass.
- PubMed VICTOR source: reachable.
- Pooled publisher-version PDF at the University of Groningen: reachable and identified as a 13-page PDF.
- ClinicalTrials.gov web-crawler check: presented a browser verification interstitial; this is not recorded as a broken source.
- DOI redirects: not adjudicated by the available web checker.
- The initial checkpoint was mistakenly placed on `main`; repository metadata showed that the public site is built from the default `master` branch. The identical verified blob was then committed to `master` with an expected-head lease. This branch check should precede future deployment assertions.
- Initial deployed narrow render: 305-pixel content viewport, 305-pixel document width, zero overflowing elements; visual first screen was clean.
- Refined harness result after removing the inline-citation false positive: pass on the deployed blob `69221398…`.

See `persona-review.md`, `reusable-guidance.md` and `verification.json` in this directory.
