"""Claim severity demo (proof of concept). Uses 25 claims from the test set, which was already scored once."""
import json
from pathlib import Path

import pandas as pd
import streamlit as st
import xgboost as xgb

# Find the saved model: next to this file (Hugging Face), or in the repo's Gate 3 folder (laptop).
HERE = Path(__file__).resolve().parent
REPO_RUN = HERE.parent / "artifacts" / "october" / "gate 3" / "runs" / "xgboost-task4"
FOLDER = HERE if (HERE / "initial_model.json").exists() else REPO_RUN

CATS = [f"cat{i}" for i in range(1, 117)]
CONTS = [f"cont{i}" for i in range(1, 15)]
MEAN_BASELINE, MEDIAN_BASELINE = 3038.30, 2116.67


@st.cache_resource
def load_model():
    model = xgb.Booster()
    model.load_model(str(FOLDER / "initial_model.json"))
    prep = json.loads((FOLDER / "initial_preprocessing.json").read_text())
    return model, prep


@st.cache_data
def load_claims():
    return pd.read_csv(HERE / "sample_test_claims.csv").set_index("id")


def predict(model, prep, claim):
    X = pd.DataFrame([claim[CATS + CONTS]])
    for c in CATS:
        value = X[c].iloc[0]
        if value in prep["rare_levels"][c]:
            value = "__rare__"
        X[c] = pd.Categorical([value], categories=prep["categories"][c])
    X[CONTS] = X[CONTS].astype(float)
    return float(model.predict(xgb.DMatrix(X, enable_categorical=True))[0])


st.set_page_config(page_title="Claim Severity Demo")
st.title("Auto claim severity: proof of concept")
st.warning("Demo only. Shows 25 past claims from our test set. Not for setting real reserves.")

model, prep = load_model()
claims = load_claims()

claim_id = st.selectbox("Pick a claim", claims.index)
claim = claims.loc[claim_id].copy()
actual = float(claim["loss"])

with st.expander("Try changing a few inputs"):
    claim["cont2"] = st.slider("cont2", 0.0, 1.0, float(claim["cont2"]), 0.01)
    claim["cont7"] = st.slider("cont7", 0.0, 1.0, float(claim["cont7"]), 0.01)
    options = sorted(set(prep["categories"]["cat80"]) - {"__rare__"} | {claim["cat80"]})
    claim["cat80"] = st.selectbox("cat80", options, index=options.index(claim["cat80"]))

prediction = predict(model, prep, claim)

left, middle, right = st.columns(3)
left.metric("Predicted cost", f"{prediction:,.0f}")
middle.metric("Actual paid", f"{actual:,.0f}")
right.metric("Miss", f"{prediction - actual:+,.0f}")

st.bar_chart(pd.Series({"Model": prediction, "Actual": actual, "Training median": MEDIAN_BASELINE,
                        "Training mean": MEAN_BASELINE}, name="Loss units"))
st.caption("Model: XGBoost A2-C03 (test MAE 1,165.29 on all 18,832 test claims). "
           "The test set was scored once before this demo was made. Fields are anonymized: patterns, not causes.")