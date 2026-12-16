# Google PSX36 reconstruction v12 — HOLD

16 December 2026, 07:45:52 UTC. Independent research checkpoint, not a completed report or release. Human verification: unconfirmed.

Study: Stutz et al., [Medical Image Analysis (2025)](https://doi.org/10.1016/j.media.2025.103556), [arXiv v2](https://arxiv.org/html/2307.02191v2), [pinned released code and data](https://github.com/google-deepmind/uncertain_ground_truth/tree/98349d8fefc5b45f0a2fa5f28fed98ded4225368). Source code Apache-2.0; released predictions/annotations CC-BY 4.0 per source README. No case-level data included.

Resumed the v3 independent JS sampler without change, cases 320–351, five temperatures, 1,000 samples per case. Merged ten contiguous checkpoints by draw-level sums. 352/1947 ordered cases, 1,760,000 case-level draws. All 80 variance identities passed (max absolute SD difference 1.2648736225084889e-14). The SD is across label draws conditional on this cohort, not a sampling CI. The modal set frequency is estimated from finite draws. Ordinary top-three inclusion and exact top-three set match are separate endpoints. Prediction blob IDs matched pinned files; complete bytes not rehashed. No new author finding or contact.

Open: original JAX, independent sampler validation, PL, published figure reproduction, released versus manuscript cohort reconciliation, human source verification, report design and browser checks. No pooling; this is an AI evaluation study. Next: resume row 352; benchmark faster independent implementation without silently combining incompatible draws. Full report held.

Reusable work: public v3 runner and merge code in 2026-12-15T224425Z; v12 aggregate CSV and JSON here. Original team may freely reuse our code and aggregate outputs subject to source rights, recheck cohort and inputs, repeat analyses and disclose contributions/AI assistance; a correction may be preferable to a new article. No publication or authorship promise.
