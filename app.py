from pathlib import Path
import pickle
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Pakistan ODI Cricket Score Predictor", layout="centered")

MODEL_PATH = Path(__file__).resolve().parent / "best_odi_model.pkl"

FEATURE_COLUMNS = [
    "Team",
    "Opponent",
    "Ground",
    "Country",
    "Format",
    "Year",
    "Overs",
    "Run Rate",
]


@st.cache_resource
def load_model(model_path: Path):
    if not model_path.exists():
        raise FileNotFoundError(f"Model file not found at: {model_path}")
    with model_path.open("rb") as file:
        return pickle.load(file)


st.title("Pakistan ODI Cricket Score Predictor")

try:
    model = load_model(MODEL_PATH)
except Exception as exc:
    st.error(f"Failed to load model: {exc}")
    st.stop()

with st.form("prediction_form"):
    team = st.text_input("Team", value="Pakistan")
    opponent = st.text_input("Opponent", value="India")
    ground = st.text_input("Ground", value="Gaddafi Stadium")
    country = st.text_input("Country", value="Pakistan")
    year = st.number_input("Year", min_value=1971, max_value=2030, value=2025, step=1)
    overs = st.number_input("Overs", min_value=1, max_value=50, value=50, step=1)
    run_rate = st.number_input("Run Rate", min_value=0.0, max_value=20.0, value=5.8, step=0.1)
    submitted = st.form_submit_button("Predict Score")

if submitted:
    input_data = {
        "Team": team.strip(),
        "Opponent": opponent.strip(),
        "Ground": ground.strip(),
        "Country": country.strip(),
        "Format": "ODI",
        "Year": int(year),
        "Overs": int(overs),
        "Run Rate": float(run_rate),
    }

    try:
        input_df = pd.DataFrame([input_data], columns=FEATURE_COLUMNS)
        prediction = model.predict(input_df)[0]
        st.success(f"Predicted Score: {round(float(prediction), 2)}")
    except Exception as exc:
        st.error(f"Prediction failed: {exc}")
