# Predicting Auto Claim Severity (Allstate 1C)

Break Through Tech AI Studio, Fall 2026. We predict the final paid amount (`loss`) of an auto insurance claim from 130 anonymized claim characteristics.

---

### 👥 **Team Members**

| Name | GitHub Handle | Contribution |
|------|---------------|--------------|
| Leng Lim | @Crient | Project coordination, XGBoost model (Approach 2), Gate 4 handoff |
| Hector Baeza | @SFhectorj | Data pipeline and preprocessing, clean rerun and artifact bundle |
| Krish Patel | @xkrish1 | Baselines and evaluation, model comparison, candidate decision report |
| Rachel Cheung | @rachelcheungg | Training folds, Ridge GLM (Approach 1), independent verification, final test evaluation |

---

## 🎯 **Project Highlights**

- Built and compared two models on 188,318 historical claims: a Ridge regression (GLM) and an XGBoost gradient-boosted tree model.
- **XGBoost scored a test MAE of 1,165.29**, about **41% lower** than predicting the average claim cost for every claim and **36% lower** than predicting the median.
- The model was chosen using training and validation data only. The reserved test set was scored **once**, at the end, under a written plan, and an independent rescore matched the result.
- Every result is reproducible: frozen data splits, saved models, SHA-256 checks on key files, and a clean rerun.

---

## 👩🏽‍💻 **Setup and Installation**

1. Clone the repository. The dataset is included at `data/allstate_claims_data.csv`.
2. Create and activate a virtual environment, then install the pinned versions:
   ```bash
   pip install pandas==2.3.2 numpy==2.3.3 scipy==1.18.1 scikit-learn==1.7.2 xgboost==3.1.1 matplotlib==3.11.2 seaborn==0.13.2 ipykernel
   ```
   On a Mac, XGBoost also needs `brew install libomp`.
3. Open a notebook in VS Code, select that environment as the kernel, and click **Run All**. Notebooks run from the `notebooks/` folder.

| Stage | Notebook |
|-------|----------|
| Data exploration (September) | `notebooks/data-understanding.ipynb` |
| Preprocessing | `notebooks/gate2_preprocessing.ipynb` |
| Training folds | `notebooks/gate2_training_folds.ipynb` |
| Ridge GLM | `notebooks/gate3_approach1_glm.ipynb` |
| Independent verification | `notebooks/gate4_independent_verification.ipynb` |
| Final test evaluation (already run once; do not rerun) | `notebooks/nov_task2_test_evaluation.ipynb` |

The XGBoost model is trained with `scripts/run_xgboost.py`; see `docs/october_xgboost_guide.md`.

---

## 🏗️ **Project Overview**

This project is part of the Break Through Tech AI Program's AI Studio, where student teams work on a real industry problem with a host company. Our challenge, hosted by Allstate, is to estimate how much a claim will finally cost.

Accurate early estimates help insurers set aside the right amount of money (reserves) and spot claims likely to become expensive. Our goal was to see whether claim characteristics can predict final cost better than simple baselines, measured by mean absolute error (MAE) in dollars.

---

## 📊 **Data Exploration**

- **Dataset:** the Allstate Claims Severity dataset. One CSV with 188,318 claims, 116 categorical fields (`cat1`–`cat116`), 14 continuous fields (`cont1`–`cont14`) and the target `loss`. All field names are anonymized.
- **Data quality:** no missing values, no duplicate rows, and every continuous value is between 0 and 1.
- **Long right tail:** the average claim (3,037) is 1.44 times the median (2,116), and the largest claim is 121,012. Taking the log of `loss` makes it close to symmetric.
- **Weak single-field signals:** no field strongly predicts `loss` alone. The strongest correlation is `cont2` at 0.14. Several fields show nonlinear patterns.
- **Redundant fields:** some continuous fields are almost copies of each other (`cont11` and `cont12` have correlation 0.994).
- **Rare categories:** many categorical fields have values that appear only a few times. We grouped categories seen fewer than 30 times in training into one "rare" group per field.

Details: `artifacts/september/findings_register.md`.

---

## 🧠 **Model Development**

- **Split:** 75% training (141,238 claims), 15% validation (28,248), 10% reserved test (18,832), with a fixed random seed. All preprocessing was learned from training data only.
- **Baselines:** predict the training mean (3,038.30) or median (2,116.67) for every claim.
- **Approach 1, Ridge GLM:** trained on log(1 + loss), then converted back to dollars. The penalty strength (alpha = 100) was chosen with 5-fold cross-validation on the training set.
- **Approach 2, XGBoost:** trained directly on `loss` with an absolute-error objective, using native categorical support. We compared five pre-planned settings of tree depth and learning rate with 5-fold cross-validation on training data, plus one planned follow-up (depth 8), which was not kept because its cross-validation error got worse.
- **Final model, XGBoost A2-C03:** depth 7, learning rate 0.05, 300 trees, 80% row and column sampling, seed 42.

---

## 📈 **Results & Key Findings**

MAE in original loss units (lower is better). Test results come from a single scoring of the reserved test set.

| Model | Validation MAE | Test MAE |
|-------|---------------:|---------:|
| **XGBoost A2-C03** | 1,167.52 | **1,165.29** |
| Ridge GLM | 1,250.45 | 1,256.26 |
| Training median | 1,802.79 | 1,819.08 |
| Training mean | 1,959.63 | 1,981.23 |

- XGBoost beats both baselines on the test set (41.2% lower MAE than the mean and 35.9% lower than the median), and its test score is almost the same as its validation score.
- Ridge GLM also beats both baselines (30.9% lower than the median).
- **Large claims are under-predicted.** For the 940 test claims above 8,512 (the training 95th percentile), XGBoost's MAE is 5,305, and it predicts 5,163 too low on average.

Records: `artifacts/november/test_evaluation/` and `docs/october_report.md`.

---

## 🚀 **Next Steps**

**Limitations**
- Fields are anonymized, so we can't explain *why* the model predicts what it does, or confirm each field is known when a claim is first filed. That is an Advisor-approved assumption.
- The September data exploration looked at the full file, including claims later placed in the test set, so the test set was sealed but not completely unseen.
- Large, expensive claims are consistently under-predicted.
- The data is one random split with no time order, so results may not carry over to future claims.

**With more time**
- Test the frozen model on newer claims from a later time period.
- Try methods aimed at large claims, such as separate models for high-cost claims.
- Work with Allstate to confirm which fields are available at filing time.

---

## 📝 **License**

To be confirmed with our Challenge Advisor.

---

## 📄 **References**

- Allstate Claims Severity dataset (Kaggle competition, 2016).
- Chen, T. and Guestrin, C. (2016). XGBoost: A Scalable Tree Boosting System. *KDD '16*.
- scikit-learn documentation: Ridge regression.

---

## 🙏 **Acknowledgements**

Thank you to our Challenge Advisor, Krystal Smuda, our AI Studio coach, Elizabeth Parnell, and the Break Through Tech team for their guidance and support.