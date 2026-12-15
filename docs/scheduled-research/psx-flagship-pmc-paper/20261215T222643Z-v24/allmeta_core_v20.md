# Actual AllMeta shared-core execution — 15 December 2026

The exact AllMeta JavaScript blob `9c24d9c908a475b961a708680906d35461673af1` (`shared/ma-core.js`) was fetched through the connected GitHub reader, fetched again by its immutable blob identity, independently verified using the Git blob SHA-1 computation (including the `blob <byte length>\0` header), and executed unmodified in an isolated JavaScript runtime. Standalone t-quantile implementation was used, without browser dependencies. This is an actual shared statistical core execution, not a run of the production Pairwise Pro browser UI or its full TruthCert receipt chain. The production HTML was inspected (blob `69b93bc6db892f342dd6d7e731ef7814b099ee38`); it references the shared core, but its UI and input/export path have not been exercised.

Source: https://github.com/mahmood726-cyber/allmeta/blob/main/shared/ma-core.js (moving branch; immutable blob API below). AllMeta README blob `f6666b0561418abdcfd5b2fc9019b0d732855967` and bus specification blob `0754d469c25a514e485ad2ec234c26d5e66853ab` rechecked. No remote repository writes.

## Results

The three 24-month mortality candidate HRs and 95% CIs match the existing `candidate_v05.csv` and bus data; no new trial effect or signoff. The actual JavaScript core used the exact settings `method: REML, knha: true, knhaFloor: true`, 95% interval, plus REML/Wald and common-effect. Both all-study and leave-one-out fits were computed (12 fits, 36 point/interval comparisons). `python verify_allmeta_v20.py` independently recalculates each fit using the prior local SciPy code and compares the receipt, source inputs, and bus data. Maximum absolute difference in log-HR or log-CI endpoint: 1.53631933841e-08. Tau² and Q also match within the explicit tolerances. This is agreement on these inputs only, not validation of all AllMeta methods or the PSX extraction process.

Heterogeneity has an important definitional distinction: the Python implementation reports the conventional Q-based I² (52.028136%); AllMeta REML reports a tau²-based I² (52.034764%). Both are legitimate conventions; their small discrepancy here is expected, not a software error. The manuscript retains the prespecified Q-based statistic and describes the AllMeta convention explicitly. The modified HK result is unchanged: HR 0.7573578166, 95% CI 0.4049844915–1.4163279690.

## Replay

`allmeta_core_receipt_v20.json` preserves the actual connector-runtime results, pinned identity, trial inputs and method options; `allmeta_parity_v20.csv` records independent numerical comparisons. The source itself was not transferred to the local package (GitHub API/raw web access was unavailable in this environment). Obtain the exact blob through authorized GitHub access, not the latest branch. Example, with an authenticated GitHub CLI if required:

```sh
gh api repos/mahmood726-cyber/allmeta/git/blobs/9c24d9c908a475b961a708680906d35461673af1 --jq '.content' | base64 --decode > ma-core.js
node allmeta_replay_v20.cjs ma-core.js > allmeta_replayed.json
python verify_allmeta_v20.py
```

The Node script checks the byte-level Git blob hash before executing, checks the bus rows against the recorded inputs and checks the replay against the receipt. It has been syntax checked and tested for rejection of a wrong blob; the end-to-end local Node replay has not been executed because the exact source file is not locally available. The original actual execution was in the connected tool's JavaScript runtime. An isolated offline workspace remains available for reviewing sources, but not for re-executing the AllMeta core until the source has been downloaded. No authentication of reviewer identities, no formal search or final clinical conclusions follow from numerical parity.
