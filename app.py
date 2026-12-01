from pathlib import Path
import pickle

import pandas as pd
import streamlit as st

# 1. PAGE CONFIGURATION (only once, must be first)
st.set_page_config(
    page_title="ODI Cricket Score Predictor",
    page_icon="🏏",
    layout="wide",
)

# 2. CONSTANTS
MODEL_PATH = Path(__file__).resolve().parent / "best_odi_model.pkl"

FEATURE_COLUMNS = [
    "Team", "Opponent", "Format", "Ground", "Year", "Toss", "Selection",
    "Wicket Lost", "Fours", "Sixes", "Extras", "Run Rate",
    "Avg Bat Strike Rate", "Highest Score", "Wicket Taken", "Given Extras",
    "Highest Individual wicket", "Batting_Team", "Opponent_Team",
]

TEAMS = ["Afghanistan", "Bangladesh", "Hong Kong", "India", "Pakistan", "Sri Lanka", "UAE"]
FORMATS = ["ODI", "T20I"]
GROUNDS = [
    "Abu Dhabi", "Chandigarh", "Chattogram", "Colombo(PSS)", "Colombo(RPS)",
    "Colombo(SSC)", "Cuttack", "Dambulla", "Dhaka", "Dubai(DSC)", "Fatullah",
    "Kandy", "Karachi", "Kolkata", "Lahore", "Mirpur", "Moratuwa", "Sharjah",
]
TOSS_OPTIONS = ["Win", "Lose"]
SELECTION_OPTIONS = ["Batting", "Bowling"]


# 3. LOAD MODEL (once, cached)
@st.cache_resource
def load_model(model_path: Path):
    if not model_path.exists():
        raise FileNotFoundError(f"Model file not found at: {model_path}")
    with model_path.open("rb") as file:
        return pickle.load(file)


# 4. HEADER (once)
st.title("🏏 ODI CRICKET SCORE PREDICTOR")
st.subheader("Machine Learning Based Score Prediction")

st.image(
    "https://images.unsplash.com/photo-1531415074968-036ba1b575da",
    caption="International Cricket",
    use_container_width=True,
)

info1, info2, info3 = st.columns(3)
with info1:
    st.info("ODI FORMAT")
with info2:
    st.info("MACHINE LEARNING")
with info3:
    st.info("SCORE PREDICTION")

st.divider()

try:
    model = load_model(MODEL_PATH)
except Exception as exc:
    st.error(f"Failed to load model: {exc}")
    st.stop()

# 5. INPUT FORM (one form only)
st.header("Enter Match Details")

with st.form("prediction_form"):
    col1, col2 = st.columns(2)

    with col1:
        batting_team = st.selectbox("Batting Team", options=TEAMS, index=4)
        bowling_team = st.selectbox("Bowling / Opponent Team", options=TEAMS, index=3)
        match_format = st.selectbox("Format", options=FORMATS, index=0)
        ground = st.selectbox("Ground", options=GROUNDS, index=14)
        year = st.number_input("Year", min_value=1971, max_value=2030, value=2025, step=1)
        toss = st.selectbox("Toss", options=TOSS_OPTIONS, index=0)
        selection = st.selectbox("Selection", options=SELECTION_OPTIONS, index=0)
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

    submitted = st.form_submit_button("🏏 PREDICT ODI SCORE", use_container_width=True)

# 6. PREDICTION
if submitted:
    if batting_team == bowling_team:
        st.warning("Batting Team and Bowling / Opponent Team must be different.")
    else:
        input_data = {
            "Team": batting_team,
            "Opponent": bowling_team,
            "Format": match_format,
            "Ground": ground,
            "Year": int(year),
            "Toss": toss,
            "Selection": selection,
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
            "Batting_Team": batting_team,
            "Opponent_Team": bowling_team,
        }

        try:
            input_df = pd.DataFrame([input_data], columns=FEATURE_COLUMNS)
            prediction = model.predict(input_df)[0]

            st.success("Prediction Completed Successfully!")
            st.metric(label="Expected Team Score", value=f"{float(prediction):.0f} Runs")

            st.write("### Match Information")
            st.dataframe(input_df, use_container_width=True)
        except Exception as exc:
            st.error(f"Prediction failed: {exc}")
