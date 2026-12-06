"""Claim severity demo (proof of concept). Uses 25 claims from the test set, which was already scored once."""
import json
from pathlib import Path

import gradio as gr
import pandas as pd
import xgboost as xgb


try:
    import spaces

    @spaces.GPU
    def _zerogpu_placeholder():
        """ZeroGPU Spaces need one GPU function to start. This one is never called."""
        return None
except ImportError:
    pass

HERE = Path(__file__).resolve().parent
REPO_RUN = HERE.parent / "artifacts" / "october" / "gate 3" / "runs" / "xgboost-task4"
FOLDER = HERE if (HERE / "initial_model.json").exists() else REPO_RUN

CATS = [f"cat{i}" for i in range(1, 117)]
CONTS = [f"cont{i}" for i in range(1, 15)]
MEAN_BASELINE, MEDIAN_BASELINE = 3038.30, 2116.67
ORDER = ["Model", "Actual", "Training median", "Training mean"]

model = xgb.Booster()
model.load_model(str(FOLDER / "initial_model.json"))
prep = json.loads((FOLDER / "initial_preprocessing.json").read_text())
claims = pd.read_csv(HERE / "sample_test_claims.csv").set_index("id")
CLAIM_IDS = [str(i) for i in claims.index]
CAT80_OPTIONS = sorted(set(prep["categories"]["cat80"]) - {"__rare__"} | set(claims["cat80"]))


def predict(claim):
    X = pd.DataFrame([claim[CATS + CONTS]])
    for c in CATS:
        value = X[c].iloc[0]
        if value in prep["rare_levels"][c]:
            value = "__rare__"
        X[c] = pd.Categorical([value], categories=prep["categories"][c])
    X[CONTS] = X[CONTS].astype(float)
    return float(model.predict(xgb.DMatrix(X, enable_categorical=True))[0])


def claim_inputs(claim_id):
    claim = claims.loc[int(claim_id)]
    return float(claim["cont2"]), float(claim["cont7"]), claim["cat80"]


def show(claim_id, cont2, cont7, cat80):
    claim = claims.loc[int(claim_id)].copy()
    claim["cont2"], claim["cont7"], claim["cat80"] = cont2, cont7, cat80
    prediction, actual = predict(claim), float(claim["loss"])
    chart = pd.DataFrame({"Guess": ORDER,
                          "Cost": [prediction, actual, MEDIAN_BASELINE, MEAN_BASELINE]})
    return f"{prediction:,.0f}", f"{actual:,.0f}", f"{prediction - actual:+,.0f}", chart


with gr.Blocks(title="Claim Severity Demo") as demo:
    gr.Markdown("# Auto claim severity: proof of concept\n"
                "⚠️ **Demo only.** Shows 25 past claims from our test set. Not for setting real reserves.")
    claim_id = gr.Dropdown(CLAIM_IDS, value=CLAIM_IDS[0], label="Pick a claim")
    with gr.Accordion("Try changing a few inputs", open=False):
        cont2 = gr.Slider(0, 1, step=0.01, label="cont2")
        cont7 = gr.Slider(0, 1, step=0.01, label="cont7")
        cat80 = gr.Dropdown(CAT80_OPTIONS, label="cat80")
    with gr.Row():
        predicted = gr.Textbox(label="Predicted cost")
        actual = gr.Textbox(label="Actual paid")
        miss = gr.Textbox(label="Miss (predicted − actual)")
    chart = gr.BarPlot(x="Guess", y="Cost", y_title="Loss units", sort=ORDER, y_lim=[0, None])
    gr.Markdown("Model: XGBoost A2-C03 (test MAE 1,165.29 on all 18,832 test claims). The test set was scored once "
                "before this demo was made. Fields are anonymized: patterns, not causes.")

    inputs, outputs = [claim_id, cont2, cont7, cat80], [predicted, actual, miss, chart]
    demo.load(claim_inputs, claim_id, [cont2, cont7, cat80]).then(show, inputs, outputs)
    claim_id.change(claim_inputs, claim_id, [cont2, cont7, cat80]).then(show, inputs, outputs)
    cont2.release(show, inputs, outputs)
    cont7.release(show, inputs, outputs)
    cat80.change(show, inputs, outputs)

if __name__ == "__main__":
    demo.launch(ssr_mode=False)