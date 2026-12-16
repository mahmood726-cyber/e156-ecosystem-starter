# PSX-MTEER v0.34 — 16 December 2026

**Scientific HOLD. Retrospective replication/update workflow pilot, not prospectively registered. AI-assisted source review only; no human sign-off, journal submission or article release.**

Start with `manuscript_draft_v34.md`, `evidence_addendum_v34.json`, and `publication_gate_v34.json`. The manuscript incorporates the formally corrected 2024 Anker review, the linked 2026 Bonnet secondary report, and the RESHAPE-HF2 design report's endpoint definition. The candidate primary 24-month mortality estimate is unchanged. Original eight reviewer ledgers and their exports remain immutable; use `review_index_v31.html` from the v32 base or the cumulative package. New contextual reference evidence is not yet in the interactive ledger. No new browser test or AllMeta execution in this iteration.

Remote dependency map:
- [v32 manuscript/reviewer/analysis base](https://github.com/mahmood726-cyber/e156-ecosystem-starter/tree/62c1319cce01714eef018196fba0138700e3d61f/docs/scheduled-research/psx-flagship-pmc-paper/20261216T063100Z-v32)
- [v33 source-version prototype](https://github.com/mahmood726-cyber/e156-ecosystem-starter/tree/082e0212dee2c1d39396b8bf533fca09eb73aea0/docs/scheduled-research/psx-flagship-pmc-paper/20261216T072400Z-v33)
- [Retrospective protocol-only archival checkpoint](https://github.com/mahmood726-cyber/e156-ecosystem-starter/commit/8579d6bfab4c2f24590983979fc75651e55d8c53)

The original project-owned PNG is verified on GitHub. Install Pillow 12.3.0 and run `python recover_forest_tiff_v34.py forest_provisional_v12.png forest_provisional_v12.tif` in a directory without an existing TIFF. The script checks input, pixel and output hashes and refuses a different result. This run reconstructed the original 37,785,806-byte TIFF byte-for-byte; the TIFF itself is not directly stored in the public archive. See `forest_tiff_recovery_v34.json`.

The local JATS 1.3 archiving DTD check passed with 37 cited references; the XML is a staging artifact only. `test_evidence_v34.py` needs the cumulative local package, including v32, v33 and their historical manifest. Five new tests and seven existing source-version tests passed. The v33 manifest's 627 entries were rechecked. Formal PubMed and ClinicalTrials.gov search requests failed DNS; exact failure receipts are preserved. No count or complete screening is inferred from targeted web discovery. The final RESHAPE-HF2 appendix/SAP, authoritative current source bytes and histories, and human adjudication remain outstanding. The public archive is incremental; the historical remote mirror and some build/test dependencies remain incomplete. No restricted source pages, private correspondence or reviewer exports are added by v34.
