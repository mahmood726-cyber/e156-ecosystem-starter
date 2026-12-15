# Actual integration check

14/14 Node checks passed, including reproducing the historical semantic defect: the old validator accepted an already-rehashed history entry naming an original reviewer as adjudicator. Replay adapter rejects it and seven other mutated entries. Both actual modules used, synthetic sessions only. Base blob matches pinned public v0.1. All clinical/human gates remain blocked; not integrated into browser. Run `node replay-integration-test.cjs`. No private data, links or study results.
