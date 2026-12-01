# October Gate 4: clean rerun and artifact bundle

Owner: Hector Baeza. Bundle ID: `october-gate4-hector-20261122-v1`.

I checked the latest work on local `main` before starting. This includes the
Gate 2 verification, Krish's comparison and error checks, Rachel's GLM
reproduction, and Leng's completed XGBoost experiment. The local base is
`692dd8f77fbea881a0640da5f7adae1083ea6178`.

I reran the training mean baseline, training median baseline, and the retained
XGBoost candidate, `A2-C03`, from a separate clean, committed copy. That model
uses depth 7, learning rate 0.05, and 300 trees. I kept the settings fixed and
fit preprocessing on training claims only. I did not repeat the search or use
validation results to change the model.

The [rerun comparison](../artifacts/october/gate%204/rerun/rerun_comparison.csv)
contains the scores. The mean baseline MAE is 1,959.63, the median baseline
MAE is 1,802.79, and the retained XGBoost MAE is 1,167.52. MAE is the average
absolute prediction error in the original loss units. All three use the same
28,248 validation claims.

The candidate's validation predictions match the saved Gate 3 predictions
exactly. Its saved model also matches byte for byte, and its fitted category
maps match. The source, split, saved folds, fitting code, and model settings
match their recorded hashes. The reserved 18,832 test claims were not fitted,
predicted, or scored. The reader skips their rows before converting losses.

**One version check remains open.** The computer used for this rerun has Python 3.13.2; the
XGBoost run records Python 3.13.5. NumPy 2.3.3, pandas 2.3.2, SciPy 1.18.1,
scikit-learn 1.7.2, and XGBoost 3.1.1 match. The rerun is marked conditional,
even though its predictions match. We still need a clean run on Python 3.13.5
before calling this an exact environment reproduction.

The first attempt reproduced the predictions but failed the full test check.
Some existing workflow tests assumed the host used the recorded Python
version. I gave those unit tests a matching environment fixture so they can
reach the lock and stage checks they are testing. The mismatch tests still
check that version changes are rejected. I did not change the training runner,
configuration, or environment guard. The second attempt used the same candidate
and passed all 93 tests. Both attempts are retained; together they used two
unchanged candidate refits and no new search configurations.

## What is included

Start with the [artifact manifest](../artifacts/october/gate%204/artifact_manifest.json).
It identifies each file by its repository path, byte count, and SHA-256 hash.
The bundle uses the existing repository files for the source, split, saved
folds, configurations, preprocessing notebooks, both model records, saved
models, predictions, comparisons, and September evidence. New evidence is in
the Gate 4 folder. Existing evidence is linked instead of copied into new tables.

- [Verified rerun receipt](../artifacts/october/gate%204/rerun/reproduction_receipt.json),
  [test output](../artifacts/october/gate%204/rerun/tests.log),
  [installed dependencies](../artifacts/october/gate%204/rerun/environment-freeze.txt),
  and [dependency check](../artifacts/october/gate%204/rerun/environment-check.txt).
- [First attempt receipt](../artifacts/october/gate%204/first_attempt/reproduction_receipt.json)
  and [test failures](../artifacts/october/gate%204/first_attempt/tests.log).
- [GLM experiment record](../artifacts/october/gate%203/approach1_glm_record.md)
  and [independent reproduction](../artifacts/october/gate%203/runs/glm-repro-20261110-rachel/reproduction_receipt.json).
- [XGBoost experiment record](../artifacts/october/gate%203/approach2_xgboost_record.md),
  [comparison including both candidates](../artifacts/october/gate%203/xgboost_results_20261112/model_comparison.csv),
  and [retained-model manifest](../artifacts/october/gate%203/xgboost_results_20261112/retained_model_manifest.json).
- [GLM error charts](../artifacts/october/gate%203/comparisons/comparison-20261107T175139Z-d1372e77/model_tail_and_cv.png).
  Those charts describe the GLM; they do not include the later XGBoost run.
- The committed reproduction source is preserved in
  [source_snapshot.bundle](../artifacts/october/gate%204/source_snapshot.bundle),
  with a readable [patch](../artifacts/october/gate%204/source_snapshot.patch).

The XGBoost `initial_*` files hold the retained depth-7 model. Its `final_*`
files hold the rejected depth-8 follow up. Use the retained-model manifest to
avoid handing off the wrong model. The Gate 3 shared comparison was written
before XGBoost completed; use Leng's later comparison for both candidates.

No new GLM fit was needed for this task. Its committed record and reproduction
are included as existing evidence. The original GLM runner was never merged
into `main`; this bundle does not claim that missing script is available there.

## How to reproduce

Use a separate clone so drafts and generated files do not affect the clean
check. The snapshot adds the reproduction script and tests to the base commit.
It was committed only in the separate copy, not on the project's working branch.
Its final commit is `aeee7320e3283d7254684eabdf20ba95b28b9f8b`.

From your current repository, choose a new destination and run:

```bash
git clone --no-hardlinks . /tmp/allstate-gate4-review
git -C /tmp/allstate-gate4-review fetch "$PWD/artifacts/october/gate 4/source_snapshot.bundle" main
git -C /tmp/allstate-gate4-review checkout --detach aeee7320e3283d7254684eabdf20ba95b28b9f8b
cd /tmp/allstate-gate4-review
git status --porcelain --untracked-files=all
```

The last command should print nothing. Create an environment outside this copy
with Python 3.13.5 and the five modeling-library versions listed above.
The [Gate 2 environment guide](../environments/gate2/README.md) explains the
Python setup and the macOS OpenMP dependency. The reproduction itself does not
need notebook-execution packages. Choose an unused output directory outside
the checkout, then run with that environment's Python:

```bash
export PYTHONDONTWRITEBYTECODE=1
python -B -m scripts.reproduce_october_gate4 --output /tmp/allstate-gate4-evidence-new
```

This reruns both constants, refits only the retained candidate, checks prediction
alignment and saved evidence, runs the tests, and records the versions and
hashes. It refuses to overwrite earlier evidence or run from a dirty checkout.
The historical Gate 3 campaign is not resumed; its old deadline and budget are
unchanged.

For the conditional Python 3.13.2 reproduction recorded here, the command also
used `--allow-python-patch-difference`. That option allows only a Python patch
version difference. Modeling-library changes still stop the run. It does not
turn the result into an exact environment match.

To check the assembled bundle's file hashes from the project root:

```python
import hashlib
import json
from pathlib import Path

root = Path.cwd()
manifest = json.loads((root / "artifacts/october/gate 4/artifact_manifest.json").read_text())
for item in manifest["files"]:
    path = root / item["path"]
    if path.stat().st_size != item["bytes"] or hashlib.sha256(path.read_bytes()).hexdigest() != item["sha256"]:
        raise ValueError(f"Bundle file changed: {item['path']}")
print("All bundle files match")
```

The manifest excludes itself to avoid a circular hash. Historical receipts keep
their original execution paths; use the manifest paths to find the bundled
copies. The source CSV remains in the repository. The bundle file stores only
the new snapshot commits and needs the recorded base commit to restore them.

## What still needs review

The next step is to record the provisional candidate or no-selection decision
and the October report. If that decision names a candidate other than the
depth-7 XGBoost reproduced here, this evidence must be extended to cover it.
Additionally, we still need to complete the independent Gate 4 checks and the November handoff and team decision.

September EDA used the full source file before the split. These results are
retrospective validation evidence, not proof of performance on future claims
or usefulness when a claim is first filed. The anonymous fields, large-claim
errors, and unknown time or group structure still limit what we can conclude.
