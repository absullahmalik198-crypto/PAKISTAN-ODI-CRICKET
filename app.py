

from pathlib import Path
import pickle
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Pakistan ODI Cricket Score Predictor", layout="centered")

MODEL_PATH = Path(__file__).resolve().parent / "best_odi_model.pkl"

FEATURE_COLUMNS = [
    "Team",
    "Opponent",
    "Format",
    "Ground",
    "Year",
    "Toss",
    "Selection",
    "Wicket Lost",
    "Fours",
    "Sixes",
    "Extras",
    "Run Rate",
    "Avg Bat Strike Rate",
    "Highest Score",
    "Wicket Taken",
    "Given Extras",
    "Highest Individual wicket",
    "Batting_Team",
    "Opponent_Team",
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
    col1, col2 = st.columns(2)

    with col1:
        team = st.text_input("Team", value="Pakistan")
        opponent = st.text_input("Opponent", value="India")
        batting_team = st.text_input("Batting Team", value="Pakistan")
        opponent_team = st.text_input("Opponent Team", value="India")
        ground = st.text_input("Ground", value="Gaddafi Stadium")
        year = st.number_input("Year", min_value=1971, max_value=2030, value=2025, step=1)
        toss = st.text_input("Toss", value="Won")
        selection = st.text_input("Selection", value="Bat")
        run_rate = st.number_input("Run Rate", min_value=0.0, max_value=20.0, value=5.8, step=0.1)
        avg_bat_sr = st.number_input("Avg Bat Strike Rate", min_value=0.0, max_value=400.0, value=92.5, step=0.5)

    with col2:
        wicket_lost = st.number_input("Wicket Lost", min_value=0, max_value=10, value=6, step=1)
        fours = st.number_input("Fours", min_value=0, max_value=100, value=22, step=1)
        sixes = st.number_input("Sixes", min_value=0, max_value=50, value=5, step=1)
        extras = st.number_input("Extras", min_value=0, max_value=100, value=12, step=1)
        highest_score = st.number_input("Highest Score", min_value=0, max_value=300, value=85, step=1)
        wicket_taken = st.number_input("Wicket Taken", min_value=0, max_value=10, value=7, step=1)
        given_extras = st.number_input("Given Extras", min_value=0, max_value=100, value=10, step=1)
        highest_ind_wicket = st.number_input("Highest Individual wicket", min_value=0, max_value=10, value=3, step=1)

    submitted = st.form_submit_button("Predict Score")

if submitted:
    input_data = {
        "Team": team.strip(),
        "Opponent": opponent.strip(),
        "Format": "ODI",
        "Ground": ground.strip(),
        "Year": int(year),
        "Toss": toss.strip(),
        "Selection": selection.strip(),
        "Wicket Lost": int(wicket_lost),
        "Fours": int(fours),
        "Sixes": int(sixes),
        "Extras": int(extras),
        "Run Rate": float(run_rate),
        "Avg Bat Strike Rate": float(avg_bat_sr),
        "Highest Score": int(highest_score),
        "Wicket Taken": int(wicket_taken),
        "Given Extras": int(given_extras),
        "Highest Individual wicket": int(highest_ind_wicket),
        "Batting_Team": batting_team.strip(),
        "Opponent_Team": opponent_team.strip(),
    }

    try:
        input_df = pd.DataFrame([input_data], columns=FEATURE_COLUMNS)
        prediction = model.predict(input_df)[0]
        st.success(f"Predicted Score: {round(float(prediction), 2)}")
    except Exception as exc:
        st.error(f"Prediction failed: {exc}")   
