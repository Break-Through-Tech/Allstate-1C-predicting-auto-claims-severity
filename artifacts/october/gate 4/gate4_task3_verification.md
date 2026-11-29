# Gate 4 Task 3: Independent Verification

Reviewer: Rachel Cheung · November 29, 2026 · [Notebook](../../../notebooks/gate4_independent_verification.ipynb) · [All checks](verification/verification_checks.csv)

**Result: 20 of 22 checks passed.** All modeling results verify. Two defects in the Gate 4 artifact bundle were sent to Hector. This task stays open until they're fixed and the notebook reports 22 of 22.

The checks were written separately from the scripts being checked. Test claims were never read or predicted, and no new model was chosen.

## What passed

| Area | Result |
| :--- | :--- |
| No overlap | Training, validation and test share no claims. CV folds and XGBoost CV predictions use training claims only. |
| Mean baseline | The constant (3,038.30) equals the training mean, is used for every claim, and its MAE (1,959.63) recomputes. Both Krish's run and Hector's rerun were checked. |
| Alignment and original-unit MAE | All 6 released prediction files have one prediction per validation claim, matched by claim ID and in loss units. Every MAE recomputes. |
| Training-only preprocessing | Leng's saved category settings match values learned from training only. Adding validation would change 10 fields. |
| Leng's XGBoost (A2-C03) | The saved model reproduces its released predictions. An independent refit uses the same rows and first split and performs equivalently (see note). |
| Candidate comparison | Krish's table recomputes. XGBoost (1,167.52) beats the GLM (1,250.45) by 82.94 and both baselines (1,959.63 and 1,802.79). A2-C06 was correctly not kept, because its training CV MAE got worse. The high-loss slice matches (1,403 claims, MAE 5,137.64). |

## Defects (owner: Hector)

| # | Defect | Status |
| ---: | :--- | :--- |
| 1 | `docs/october_gate4_reproduction.md` is missing. It's listed in the artifact manifest and linked from the Gate 4 overview, but it isn't on `main` or in the source snapshot. | Open |
| 2 | `rerun/environment-check.txt` on `main` (29 bytes) doesn't match the 302-byte file recorded in the manifest. | Open |

**Recheck:** after the fix is merged, pull `main` and rerun the notebook.

## Note (not a defect)

An exact refit of the XGBoost model is only possible on a Mac, because its column sampling (`colsample_bytree = 0.8`) differs between Mac and Linux builds. A Linux refit gave MAE 1,169.00 vs 1,167.52 and the same decision. Hector's Mac rerun matched exactly. The first run of this check required an exact match and failed for this reason, so it was changed.