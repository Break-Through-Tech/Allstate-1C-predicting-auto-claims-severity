# November Task 2: Frozen Data and Final Evaluation Plan

Owner: Rachel Cheung · Issue #60 · December 1, 2026 · Dry run: [notebook](../../notebooks/nov_task2_test_scoring_dry_run.ipynb), [receipt](task2_dry_run_receipt.json)

**Status: PROPOSED.** The team approves this plan at the Gate 4 review. The test set stays sealed until every condition in Section 4 is met.

This plan freezes everything the final evaluation uses, so the 18,832 reserved test claims are scored **once**, with rules set before anyone sees a result.

## 1 Frozen data and models

Nothing below may change before the test evaluation. The dry-run notebook confirms each file still matches its SHA-256.

| What | File | SHA-256 (first 12) |
| :--- | :--- | :--- |
| Source data (188,318 claims) | `data/allstate_claims_data.csv` | `74037cb248a1` |
| Split `october-split-v1` (141,238 train / 28,248 validation / 18,832 test) | `gate 1/october_partition_manifest.csv` | `18e69673953f` |
| Training CV folds | `gate 2/cv_folds/october_cv_folds.csv` | `82fb7f3d9899` |
| **Retained candidate:** XGBoost A2-C03 (depth 7, 300 trees, seed 42) | `gate 3/runs/xgboost-task4/initial_model.json` | `ba3aa4addc90` |
| Its preprocessing (category lists, rare levels) | `gate 3/runs/xgboost-task4/initial_preprocessing.json` | `dfef502c313b` |
| Ridge GLM configuration (`alpha` = 100) | `gate 2/approach1_glm_config.json` | `f87decbdb5b9` |
| Baseline constants: training mean 3,038.297456, median 2,116.665 | `gate 2/baselines/…0e9ea822/baseline_run_receipt.json` | `f36b4196b638` |

All paths are under `artifacts/october/` except the source data.

## 2 What gets scored on the test set

| Model | How its test predictions are made | Role |
| :--- | :--- | :--- |
| **XGBoost A2-C03** | The saved model, unchanged, with its saved preprocessing | Primary candidate |
| Training-mean constant | 3,038.297456 for every claim | Required baseline |
| Training-median constant | 2,116.665 for every claim | Comparator |
| Ridge GLM | Refit on the 141,238 training claims with the frozen config (no model file was saved in October) | Secondary comparison |

**No retraining on validation or test data, no tuning, no new models, and no changes after seeing test results.**

## 3 Scorer and metrics

- **Scorer:** `score_test` in the dry-run notebook. The shared evaluator (`scripts/evaluation.py`) deliberately cannot score the test set. `score_test` requires exactly one finite, positive prediction for each of the 18,832 test claims, and nothing else, and joins predictions to the truth by claim ID.
- **Primary metric:** MAE in original `loss` units, for each model in Section 2.
- **Comparison:** the change in MAE for the candidate and the GLM against both constants. The candidate counts as better only if its MAE is strictly lower than both constants on the same 18,832 claims.
- **High-loss diagnostic:** MAE and mean signed error on test claims above the **training** 95th percentile (8,511.919). This is a diagnostic only, not a selection rule.
- **Reported results:** every score is reported whatever the outcome, including if the candidate does worse than in validation.

## 4 Test-access decision

The test set may be opened only when **all** of these are true:

1. The team has approved Gate 4 (issue #49, PR #72).
2. The team has approved this plan.
3. The dry run passes (currently 17 of 17; see Section 5).
4. Krish has reviewed this plan and the scorer (issue #61).

**Proposed process:** Rachel runs the test evaluation once, in a single notebook that reads test `loss` only after all predictions are saved. Krish then independently rescores the saved predictions for #61. **Not yet approved; confirm at the Gate 4 review.**

## 5 Dry-run result

The scorer was run on **fake losses** for the real test claim IDs. No real test `loss` was read. **17 of 17 checks passed:**

- All 8 frozen files match their SHA-256.
- The test partition has 18,832 claims.
- Perfect predictions score 0, and a constant prediction matches a hand calculation.
- Row order doesn't change the score, and the high-loss slice uses the frozen threshold.
- It refuses a missing claim, a duplicate claim, a training or validation claim, and missing, infinite or negative predictions.

## 6 How to read the results

- September's EDA looked at all 188,318 claims, including the test set, so the test set is **sealed, not unseen**. Test results are an internal check on this file, not proof of performance on future claims.
- Which fields are known when a claim is first filed is an Advisor-approved assumption, not verified.
- Validation was reused for several comparisons in October, so test MAE may be somewhat worse than validation MAE.
- Large claims were heavily under-predicted in validation, and this is expected to continue.