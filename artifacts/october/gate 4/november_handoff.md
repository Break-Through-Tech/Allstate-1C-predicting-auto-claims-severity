# October modeling handoff for final evaluation and presentation

Prepared for the Allstate 1C team by Gechleng Lim (Leng), November 29, 2026, for [issue #49][task49]. This is the original schedule's **November handoff**: close October modeling and carry its evidence into the existing final evaluation and presentation tasks. No additional modeling phase is proposed.

**Review status: Leng reviewed and approved the two documentation deliverables for submission; October Gate 4 remains open.** Retain XGBoost **A2-C03, depth 7**, as the technical recommendation, pending the actual team decision. PRs #69–#71 were merged December 1 (main `e3ce886838cbef27c1b4c1ca492e72d18e0d52b7`) and Rachel's integrated recheck passed 22/22 (updated December 2 by Rachel, with Leng's agreement); the conditional reproduction remains outstanding. The [decision and sign-off record](gate4_signoff.md) is pending; this handoff does not authorize reserved-test evaluation.

## Results and retained candidate

All validation MAEs below use the same **28,248 validation claims**, exact ID alignment, and original `loss` units. They are retrospective results, not evidence of performance on future claims. Sources: [saved comparison](../gate%203/xgboost_results_20261112/model_comparison.csv), [prediction audit](../gate%203/xgboost_results_20261112/results_audit.json), and Krish's [provisional decision][decision] in merged PR #69.

| Model | Validation MAE | Training pooled OOF MAE | Disposition |
| --- | ---: | ---: | --- |
| Training mean constant | 1959.630916 | — | Benchmark |
| Training median constant | 1802.793854 | — | Benchmark |
| Ridge GLM | 1250.453333 | 1245.404448 | Retained family comparison |
| XGBoost A2-C03, depth 7 | 1167.515314 | 1163.675270 | Retained Approach 2; provisional overall candidate |
| XGBoost A2-C06, depth 8 | 1166.681104 | 1164.085200 | Follow-up not retained |

A2-C03 improves validation MAE by **40.42% versus the mean** and **35.24% versus the median**. The approximately 31% presentation callout belongs to **Ridge versus the median** (30.64%). A2-C06's OOF MAE increased by **0.409930**; the recorded rule required a decrease of at least **1.0**. Its 0.834209 lower validation MAE cannot reverse that rule. Krish recommends the lowest-validation-error policy-retained candidate that strictly beats both constants; no across-family tie changes this outcome.

High-loss limitation: for validation losses above the **training p95 of 8511.919**, A2-C03 has **1,403 claims**, MAE **5137.637786** and mean signed error **−4965.467733** (`prediction − actual`). The strong negative bias indicates substantial underprediction. These are descriptive validation diagnostics from [PR #69][diagnostics], not reserved-test results or a business acceptance threshold.

## Evidence and pipeline versions

The original handoff was prepared from `bff9e87918062639592bdfc385b59dd7b8d6c28f`, with PRs #67 and #68 merged. This December 2 correction preserves Rachel's update `129a09a46cf3642a9a90d94eb65e9c9b89b96fa1` and was reviewed against main `402aecd4e682fe295e09d1f513b895c113c05123`, including PRs #69–#71 and #74. Historical XGBoost fitting used code commit `98a437544ced5f504ead1cd9740c2f94248a644b`; its results were committed as `e18f41115495a5e2193f760fa6d226b0ad0e58ba`. New documentation does not change those run identities.

| Component | Authoritative evidence and version |
| --- | --- |
| Source and feature roles | [Data dictionary v1.1.0](../../september/data_dictionary_v1.1.0.csv); source `data/allstate_claims_data.csv`, 188,318 claims, 116 categorical and 14 continuous predictors; exclude ID, loss and partition labels |
| Frozen split | [Partition manifest](../gate%201/october_partition_manifest.csv), [split design](../../../docs/october_split_design.md); `october-split-v1`, seed 42, 75/15/10; 141,238 train / 28,248 validation / 18,832 reserved test |
| Five training folds | [Saved fold assignments](../gate%202/cv_folds/october_cv_folds.csv); exact training population, no validation/test claims |
| Shared preprocessing | [Notebook](../../../notebooks/gate2_preprocessing.ipynb); rare categories learned on fitting rows only, held-out rows transform only |
| Constants and evaluator | [Baseline runner](../../../scripts/run_baselines.py), [shared MAE evaluator](../../../scripts/evaluation.py), [evaluation guide](../../../docs/october_evaluation_guide.md); constants learned from training: mean 3038.297456, median 2116.665 |
| Ridge GLM | [Receipt](../gate%203/comparison_inputs/glm-20261103T055706Z-0748a4b5/run_receipt.json), [reproduction receipt](../gate%203/runs/glm-repro-20261110-rachel/reproduction_receipt.json), [explainer](../gate%203/approach1_glm_explainer.md); run `glm-20261103T055706Z-0748a4b5`, alpha 100, log1p target with recorded inverse/clipping, 808 encoded features |
| XGBoost code and configuration | [Runner](../../../scripts/run_xgboost.py), [approved config](../gate%202/approach2_xgboost_config.json), [runner guide](../../../docs/october_xgboost_guide.md), [explainer](../gate%203/approach2_xgboost_explainer.md) |
| Retained artifacts | [Retained model manifest](../gate%203/xgboost_results_20261112/retained_model_manifest.json): use `initial_model.json`, `initial_preprocessing.json`, `initial_validation_predictions.csv` in `gate 3/runs/xgboost-task4/`. The `final_*` files belong to rejected depth 8 |
| Campaign and iteration | [Run receipt](../gate%203/runs/xgboost-task4/run_receipt.json), [experiment record](../gate%203/approach2_xgboost_record.md), [scoped readiness decision](../gate%203/xgboost_readiness_decision_20261112.md); run `xgboost-task4-20261112T071650.896576Z`, 30 CV fits, two refits, no failed fits; elapsed approximately 4m55s |
| Clean rerun bundle | [Existing artifact manifest](artifact_manifest.json), [receipt](rerun/reproduction_receipt.json), [source snapshot](source_snapshot.bundle); bundle `october-gate4-hector-20261122-v1`, base `692dd8f77fbea881a0640da5f7adae1083ea6178`, rerun snapshot `aeee7320e3283d7254684eabdf20ba95b28b9f8b`; reproduction instructions were added in merged [PR #71][reproduction] |
| Overall decision and report | Krish's [candidate decision][decision] and [October report][report], pinned to PR #69 head `0f2d728e574075b03c90be425a19e4c5f135df66`; merged to main December 1 |
| Independent verification | Rachel's integrated [review][review] and [receipt][reviewreceipt] at main `e3ce886838cbef27c1b4c1ca492e72d18e0d52b7` (merged PR #70): **22/22 passed, no defects**. The original November 29 result at `85364958b8e73d4a2a63c6fc42afd9963282017b` was 20/22 and remains historical evidence |

XGBoost A2-C03 uses 300 trees, learning rate 0.05, depth 7, seed 42, four threads, native categorical handling, rare threshold 30, identity target, `reg:absoluteerror`, histogram trees, `subsample=0.8`, `colsample_bytree=0.8`, and no early stopping. Full settings and stage environments are in the config and receipt. All learned preprocessing was fitted inside each training fold; validation releases used the full-training fitted preprocessing. The completed 5+1 campaign's budget and deadline do not authorize further fits.

Approved campaign environment: **CPython 3.13.5; numpy 2.3.3; pandas 2.3.2; scipy 1.18.1; scikit-learn 1.7.2; XGBoost 3.1.1**. Hector's rerun matched all five package pins and the saved model, preprocessing and validation predictions, but used **Python 3.13.2**, so its recorded status remains `CONDITIONAL_PYTHON_PATCH_MISMATCH`.

| Frozen input | SHA-256 |
| --- | --- |
| Source CSV | `74037cb248a1064e4d578692a4f4e5d8492ed1b2033daf643496e1b68b14ae03` |
| Partition manifest | `18e69673953fa61cbbabdd0421e83d31bd46b6f93356a2227793c6013e0850f1` |
| Saved folds | `82fb7f3d9899af71a61f3e3f1b0117f88ac97b0255070253fd8190ec2c7bfcd1` |

Reuse the existing 221-entry manifest and retained-model manifest rather than create a second manifest. The bundle is versioned evidence: its reproduction driver and some test versions live in the source snapshot, not the current checkout. Later reports may intentionally differ from their historical bundle versions; compare each artifact at its declared revision. Do not rewrite old receipts or regenerate the frozen bundle to make the current tree appear identical.

## Reserved-test boundary and approval scope

The reviewed October split/fold guards, saved prediction IDs and receipts support exclusion of reserved test claims from October fitting, CV selection, prediction and scoring. The clean-rerun receipt records `test_targets_read=false` and `test_predictions_generated=false`; Rachel's saved receipt records zero test targets and predictions. This local handoff work does not parse reserved-test targets or generate predictions.

**Historical limitation:** September EDA examined the full labeled file before partitioning. The reserved partition is therefore not historically unseen, and retrospective random-split evaluation is not independent prospective validation. Repository evidence cannot prove that nobody ever accessed a file outside recorded workflows.

The [November 12 readiness decision](../gate%203/xgboost_readiness_decision_20261112.md) approves the bounded Approach 2 experiment; **Leng is its only evidenced approver**. It is not a full-team signature or blanket October Gate 1–3 approval. [September Gate 4 sign-off](../../september/gate4_signoff.md) records its own October 6 approvals and does not approve October Gate 4.

The [Gate 1 recorded Advisor correspondence](../gate%201/gate1_signoff.md) identifies Krystal's reply on **October 12**, while the [recommendation register](../../september/october_recommendation_register.md) labels the guidance **October 13**. It permits a filing-time availability assumption and recommends reserved-test evaluation with training-only CV; it does not establish individual feature lineage, approve A2-C03, or supply final gate approval. The original email was not independently reopened during this handoff review. The November 29 review did not locate a separate PO sign-off or applicable test-release authorization; subsequent reported evaluation activity is distinguished below.

## Outstanding integration and risk decisions

**Current status, December 2:** [#69][pr69], [#70][pr70] and [#71][pr71] were merged December 1; their integrated main revision is `e3ce886838cbef27c1b4c1ca492e72d18e0d52b7`. Rachel's own [receipt][reviewreceipt] records **22/22 passed, no defects**. This supersedes the November 29 open-PR and recheck-pending status; the historical 20/22 receipt remains unchanged. Rachel also explicitly supplied **Yes (November 30), evidence PR #70** in her [PR #72 comment][rachelresponse]. Her individual response is recorded in the sign-off; the team gate decision and presentation remain pending.

| Outstanding item | Needed before claiming completion | Proposed contact |
| --- | --- | --- |
| Two artifact corrections | **Done December 1:** PR #71 merged; Rachel's recheck against the integrated revision passed 22/22 | Hector / Rachel |
| Receipt versus replacement lineage | **Reviewer acceptance recorded:** Rachel's integrated [review][review] explicitly accepts the documented replacement. PR #71's manifest records `9bc9eff8…` for the committed 29-byte `environment-check.txt`; the historical rerun receipt retains `f85aac30…` for the unavailable original 302-byte file. Preserve both identities; this acceptance does not resolve the Python-version condition or substitute for the team gate decision | Hector / Rachel |
| Conditional environment | Resolve the Python 3.13.2 versus 3.13.5 reproduction prerequisite; matching predictions alone does not close the exact-version condition. Any rerun requires separately authorized work | Hector / team |
| Verification narrative | **Reconciled in merged PR #70:** the receipt names Darwin arm64 (MAE 1167.52, exact match). Rachel's review reports a separate Linux refit at 1169.00 and attributes the difference to column sampling between builds, with the same candidate decision. These are recorded run observations, not a guarantee about every platform | Rachel |
| Gate-wide readiness | Record the actual disposition of any remaining Gates 1–3 conditions, candidate endorsement and Gate 4 outcome | Team |
| Model limitations | Carry high-loss underprediction, anonymous predictors, unverified filing-time lineage, unknown time/group structure, prior EDA exposure and absent repeated-seed stability into final results | Team / Advisor |

Deferred feature work remains deferred: high-cardinality encoders, rare-level thresholds, correlated-predictor handling, alternative target transforms and model-family exploration from the recommendation register are not new Task #49 experiments. Krish's later-cohort confirmation is **proposed, not executed**; it needs suitable data, lineage and an approved protocol. No new training or tuning is needed for this handoff.

Advisor questions to carry forward: which fields and timestamps truly exist at filing; whether claim groups or temporal structure require a different evaluation; what later cohort could independently confirm the result; what high-loss error is acceptable for the intended use; and how the project brief's aspirational MAE target should relate to final success criteria. The current MAE improvement is not a deployment approval. Confirm presentation timing and final evaluation expectations with the coach/Advisor.

## Subsequent final evaluation activity

The [README at main `402aecd`][currentreadme], merged through [PR #74][pr74] on December 2 (America/New_York), reports completed final-test evaluation and an independent rescore. Open [PR #73][pr73], head `65c3540ba93536d6d917f68ffc5c230a2de607c1`, reports a December 2 evaluation after team and Challenge Advisor approval, plus a rescore performed by Rachel on Krish's behalf with his agreement. These are attributed reports of subsequent activity. This documentation correction did not inspect reserved-test data, prediction contents or evaluation notebooks, rerun scoring, or independently verify the underlying approval records.

At the reviewed main revision, the README's referenced `artifacts/november/test_evaluation/` directory and `notebooks/nov_task2_test_evaluation.ipynb` are absent; the paths are proposed in PR #73. That PR remains open and is outside this submission. Reconcile its approval sources, evaluation evidence and issue dispositions through its own review. Do not infer a completed Gate 4 presentation, collective decision, PO sign-off or board update from the README, Rachel's individual response, or this documentation merge. This handoff does not retroactively authorize evaluation. Preserve the original October training/validation evidence and its limitations separately from the reported later evaluation.

## Existing November tasks and presentation readiness

Use the existing [November milestone][novmilestone] and [board][board]. The [shared assignment][assignment] records the owners and dates below; the December 2 GitHub recheck confirms #60–65 are open without formal assignees. Shared-plan ownership is recorded separately. Board columns and the shared materials were not re-audited in this correction; the November 29 review could not verify board columns because its credential lacked `read:project`. The November 17 and 27 dates are past; confirm current completion evidence and agree revised dates where work remains open.

| Existing issue | Shared-plan owner / target | Current evidence and next completion check |
| --- | --- | --- |
| [#60 Freeze data and evaluation plan][i60] | Rachel / Nov 17 | Open PR #73 proposes the frozen plan and reports evaluation after approval. Review its explicit approval sources, protocol, scorer, metrics/high-loss rule and dry-run evidence; this handoff does not authorize or repeat test access |
| [#61 Independent verification][i61] | Krish / Nov 27 | PR #73 reports Rachel's rescore on Krish's behalf with his agreement. Review that evidence and the issue's acceptance requirements separately; Rachel's October 22/22 review is a different task |
| [#62 Findings and README][i62] | Hector / Dec 1 | README update merged through PR #74. It reports later test results whose referenced artifacts remain in open PR #73; review that integration and remaining findings requirements before claiming full task completion |
| [#63 Presentation outline][i63] | Hector / Dec 1 | Existing outline and hook provide a starting point. Add retained XGBoost evidence; confirm the required duration and speaker transitions |
| [#64 Slide template][i64] | Leng / Dec 2 | A shared Canva deck is linked from the presentation plan. Confirm actual template access/layout, add verified results and check placeholders, names/headshots/schools and source notes |
| [#65 Individual preparation][i65] | Rachel, Leng, Hector, Krish / Dec 4 | Speaker plan exists; each member still confirms assigned slides, notes and rehearsal readiness |

The [presentation plan][presentation] describes 14 Canva slides, names in the upper-right corner, headshots on slide 2, content placeholders and a 15-minute target before Q&A. The [existing outline][outline] already supplies the narrative, baselines, split and limitations, but still introduces XGBoost as a planned comparison. Update that language to the verified A2-C03 result and keep the Ridge-specific 31% callout accurate. The assignment asks for a **10-minute outline**, so reconcile timing before rehearsal.

The linked [Canva deck][canva] could not be inspected through the available web reader during the original review. Its existence as a link is verified; edit access, rendered layout, completed placeholders and final content are **unverified**. Therefore #64 is partially evidenced, not marked complete. #63 has reusable outline content; #65 has planning evidence, not proof of rehearsal or presentation. No cloud materials were edited. Distinguish October validation results from the later test results reported by PRs #73/#74. Cite their exact evidence and review status; do not label validation numbers as test results or present the missing gate record as completed.

Suggested handoff discussion: summarize the retained model and evidence, review blockers and test limits, agree the gate disposition, then confirm the existing November tasks and presentation timing. Record actual attendance, approvals and dissent in the sign-off file after the meeting.

## Draft team message

> October's modeling handoff is ready for review, with A2-C03 (depth 7) as the technical recommendation. PRs #69–#71 are merged; Rachel's integrated recheck passed 22/22, she accepted the documented environment-file replacement, and her November 30 Yes response is recorded. The Python-version condition, actual team gate decision, presentation and board update remain open. PR #74's README is merged; open PR #73 reports final evaluation and a rescore after approval. Please review those approval sources and artifacts through PR #73 and reconcile #60/#61 without rerunning scoring. Hector: please help resolve the Python-version condition and confirm the remaining findings (#62) and outline (#63). Krish: please review the reported rescore and its acceptance requirements. I'll check the existing Canva template (#64). Everyone: confirm slides, notes, rehearsal, presentation timing and current dates for #65, and record the actual Gate 4 decision and presentation evidence.

This message is a draft for Leng to review and send. No message or board update has been posted.

## Historical submission validation

Checks completed and repeated for submission November 29 using CPython 3.13.5 in the existing `allstate-btt` environment:

- **58 synthetic tests passed**: evaluator/baseline and comparison tests from the worktree, plus candidate-decision tests and comparison code loaded in memory from the pinned PR #69 head. No open PR was applied to the checkout and no model fitting was executed.
- **53 documentation link targets checked**: local files exist and pinned GitHub blob paths resolve in the fetched commits. GitHub issue/milestone status and shared Docs were read through their services. This does not verify Canva access, rendered slides or board columns.
- Independently recomputed all six saved validation prediction scores (both constants, Ridge, C03, C06 and the Gate 4 rerun) and both XGBoost OOF scores. Prediction coverage exactly matched the appropriate frozen IDs; each score agreed within `1e-9`. Gate 4 retained predictions match C03 exactly. Only training/validation targets were parsed after an ID filter.
- Confirmed partition counts, disjointness, exact training-fold coverage, source/split/fold SHA-256 values and all retained-manifest artifact/receipt hashes.
- Reconstructed the declared source patch in memory and checked the main-base bundle with PR #71's corrected manifest and reproduction guide: **221/221** entries match. This was a simulated overlay, not a merge or Rachel's later integrated 22/22 recheck. At submission, reviewer acceptance of the environment-file replacement was outstanding; Rachel subsequently recorded that acceptance in the integrated review. The old receipt and replacement retain their different historical identities.
- Confirmed only these two new documentation files are present as local changes; whitespace checks passed. Historical test totals remain reports of those runs, not new GitHub CI results.

No production code, model, prediction, config, historical receipt or frozen manifest is changed by this handoff. Preparation and validation performed no training, test scoring, messaging or board updates. Leng authorized committing these two documents, pushing the Task 4 branch and opening a review PR referencing issue #49 without closing it; that submission approval is separate from the pending gate decision.

The December 2 correction is limited to this handoff and `gate4_signoff.md`, plus the PR #72 description. Its documentation and integration checks are recorded in the PR description separately from the historical November 29 tests above. Leng's authorization to synchronize, correct and merge the documentation does not supply a team gate response or authorize reserved-test access. Issue #49 remains open for its presentation and board-update requirements.

[task49]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/issues/49
[pr69]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/pull/69
[pr70]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/pull/70
[pr71]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/pull/71
[decision]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/blob/0f2d728e574075b03c90be425a19e4c5f135df66/docs/october_candidate_decision.md
[report]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/blob/0f2d728e574075b03c90be425a19e4c5f135df66/docs/october_report.md
[diagnostics]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/blob/0f2d728e574075b03c90be425a19e4c5f135df66/artifacts/october/gate%204/candidate_decision/decision-20261124T070336Z-7db5f673/high_loss_diagnostics.csv
[review]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/blob/e3ce886838cbef27c1b4c1ca492e72d18e0d52b7/artifacts/october/gate%204/gate4_task3_verification.md
[reviewreceipt]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/blob/e3ce886838cbef27c1b4c1ca492e72d18e0d52b7/artifacts/october/gate%204/verification/verification_receipt.json
[rachelresponse]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/pull/72#issuecomment-7302740028
[pr73]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/pull/73
[pr74]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/pull/74
[currentreadme]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/blob/402aecd4e682fe295e09d1f513b895c113c05123/README.md
[reproduction]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/blob/3919eef472c4d1222b95fc00a7b06496f130e5e9/docs/october_gate4_reproduction.md
[novmilestone]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/milestone/3
[board]: https://github.com/orgs/Break-Through-Tech/projects/49
[assignment]: https://docs.google.com/document/d/1h2CEHRTCeREO5ySjo0mSYnVnJyGjYZxh8w2CHGctgG4/edit
[presentation]: https://docs.google.com/document/d/1IL6QItB8SyTl9BhvvyUcgJwwEt697eRcVxSJVi5Q46w/edit
[outline]: https://docs.google.com/document/d/1QkJHqMv52xQDID9liDLXP01d3166pQdL/edit
[canva]: https://www.canva.com/design/DAHa2rdY958/4qotZY529lzZKcsmDVWU3A/edit
[i60]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/issues/60
[i61]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/issues/61
[i62]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/issues/62
[i63]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/issues/63
[i64]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/issues/64
[i65]: https://github.com/Break-Through-Tech/Allstate-1C-predicting-auto-claims-severity/issues/65
