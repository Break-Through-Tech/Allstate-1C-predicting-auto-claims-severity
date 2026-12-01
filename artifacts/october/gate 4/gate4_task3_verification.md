# Gate 4 Task 3: Independent Verification

Reviewer: Rachel Cheung · November 30, 2026 · [Notebook](../../../notebooks/gate4_independent_verification.ipynb) · [All checks](verification/verification_checks.csv)

**Result: 22 of 22 checks passed** on `main` with PR #69 (Krish) and PR #71 (Hector) merged. The first run on November 29 passed 20 of 22. Both defects were in the artifact bundle, were sent to Hector, and are now fixed.

The checks were written separately from the scripts being checked. Test claims were never read or predicted, and no new model was chosen.

## What passed

| Area | Result |
| :--- | :--- |
| No overlap | Training, validation and test share no claims. CV folds and XGBoost CV predictions use training claims only. |
| Mean baseline | The constant (3,038.30) equals the training mean, is used for every claim, and its MAE (1,959.63) recomputes. Both Krish's run and Hector's rerun were checked. |
| Alignment and original-unit MAE | All 6 released prediction files have one prediction per validation claim, matched by claim ID and in loss units. Every MAE recomputes. |
| Training-only preprocessing | Leng's saved category settings match values learned from training only. Adding validation would change 10 fields. |
| Leng's XGBoost (A2-C03) | The saved model reproduces its released predictions. An independent refit on training data uses the same rows and first split (see note on platforms). |
| Candidate comparison | Krish's table recomputes. XGBoost (1,167.52) beats the GLM (1,250.45) by 82.94 and both baselines (1,959.63 and 1,802.79). A2-C06 was correctly not kept, because its training CV MAE got worse. The high-loss slice matches (1,403 claims, MAE 5,137.64). |
| Artifact bundle | All 221 files in the manifest exist with their recorded SHA-256. |

## Defects (owner: Hector)

| # | Defect | Status |
| ---: | :--- | :--- |
| 1 | `docs/october_gate4_reproduction.md` was missing. | Fixed in PR #71; rechecked. |
| 2 | `rerun/environment-check.txt` didn't match its manifest entry. | Fixed in PR #71; rechecked. The original 302-byte file is unavailable, so the manifest now records the committed 29-byte file (`9bc9eff8…`). I accept this documented replacement. The historical rerun receipt keeps the original hash (`f85aac30…`). |

## Note on platforms

The XGBoost refit matches the saved model exactly only on a Mac, because its column sampling (`colsample_bytree = 0.8`) differs between Mac and Linux builds. On my Mac the refit matched exactly (MAE 1,167.52). A separate Linux run gave 1,169.00, with the same rows sampled, the same first split and the same decision. The notebook now records which computer each run used.

## Not covered by this review

The Python 3.13.2 vs 3.13.5 condition on Hector's rerun is for Hector and the team to resolve.