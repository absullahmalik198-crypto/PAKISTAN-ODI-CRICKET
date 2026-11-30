
from pathlib import Path
import pickle
import pandas as pd
import streamlit as st

<<<<<<< HEAD
# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="ODI Cricket Score Predictor",
    page_icon="🏏",
    layout="wide"
)

# --------------------------------
# 2. LOAD TRAINED MODEL
# --------------------------------
=======
st.set_page_config(page_title="Pakistan ODI Cricket Score Predictor", layout="centered")
>>>>>>> 360a296ab5a458c2e2d042d0970ce9e4b1cf9b6f

MODEL_PATH = Path(__file__).resolve().parent / "best_odi_model.pkl"

@st.cache_resource
def load_model():
    with open(MODEL_PATH, "rb") as file:
        model = pickle.load(file)
    return model

model = load_model()

# --------------------------------
# 3. FEATURE COLUMNS
# --------------------------------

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

<<<<<<< HEAD
# --------------------------------
# 4. APPLICATION TITLE
# --------------------------------
=======
TEAMS = [
    "Afghanistan",
    "Bangladesh",
    "Hong Kong",
    "India",
    "Pakistan",
    "Sri Lanka",
    "UAE",
]

FORMATS = ["ODI", "T20I"]

GROUNDS = [
    "Abu Dhabi",
    "Chandigarh",
    "Chattogram",
    "Colombo(PSS)",
    "Colombo(RPS)",
    "Colombo(SSC)",
    "Cuttack",
    "Dambulla",
    "Dhaka",
    "Dubai(DSC)",
    "Fatullah",
    "Kandy",
    "Karachi",
    "Kolkata",
    "Lahore",
    "Mirpur",
    "Moratuwa",
    "Sharjah",
]

TOSS_OPTIONS = ["Win", "Lose", "win"]
SELECTION_OPTIONS = ["Batting", "Bowling"]
>>>>>>> 360a296ab5a458c2e2d042d0970ce9e4b1cf9b6f

st.title("🏏 ODI CRICKET SCORE PREDICTOR")

<<<<<<< HEAD
st.write(
    "Predict the expected ODI cricket score "
    "using a trained Machine Learning model."
)
=======
@st.cache_resource
def load_model(model_path: Path):
    if not model_path.exists():
        raise FileNotFoundError(f"Model file not found at: {model_path}")
    with model_path.open("rb") as file:
        return pickle.load(file)
>>>>>>> 360a296ab5a458c2e2d042d0970ce9e4b1cf9b6f

st.divider()

# --------------------------------
# 5. USER INPUT SECTION
# --------------------------------

st.header("Enter Match Details")

col1, col2 = st.columns(2)

with col1:

    team = st.selectbox(
        "Select Batting Team",
        ["Pakistan", "India", "Australia", "England",
         "South Africa", "New Zealand", "Sri Lanka",
         "Bangladesh", "Afghanistan", "West Indies"]
    )

    opponent = st.selectbox(
        "Select Opponent Team",
        ["India", "Pakistan", "Australia", "England",
         "South Africa", "New Zealand", "Sri Lanka",
         "Bangladesh", "Afghanistan", "West Indies"]
    )

    ground = st.text_input(
        "Enter Ground",
        placeholder="Example: Lahore"
    )

    country = st.text_input(
        "Enter Country",
        placeholder="Example: Pakistan"
    )

with col2:

    year = st.number_input(
        "Select Year",
        min_value=2000,
        max_value=2027,
        value=2026,
        step=1
    )

    overs = st.selectbox(
        "Select Overs",
        [35, 50]
    )

    run_rate = st.number_input(
        "Enter Run Rate",
        min_value=0.0,
        max_value=20.0,
        value=0.0,
        step=0.1
    )

    match_format = st.selectbox(
        "Select Format",
        ["ODI"]
    )

st.divider()

# --------------------------------
# 6. PREDICTION BUTTON
# --------------------------------

if st.button("🏏 PREDICT ODI SCORE", use_container_width=True):

<<<<<<< HEAD
    try:

        # Prepare user input
        input_data = {
            "Team": team,
            "Opponent": opponent,
            "Ground": ground,
            "Country": country,
            "Format": match_format,
            "Year": int(year),
            "Overs": int(overs),
            "Run Rate": float(run_rate),
        }

        # Convert into DataFrame
        input_df = pd.DataFrame(
            [input_data],
            columns=FEATURE_COLUMNS
        )

        # Predict score
        prediction = model.predict(input_df)[0]

        # Display result
        st.success("Prediction Completed Successfully!")

        st.subheader("Predicted ODI Score")

        st.metric(
            label="Expected Team Score",
            value=f"{float(prediction):.2f} Runs"
        )

        st.write("### Match Information")

        st.dataframe(input_df, use_container_width=True)

    except Exception as error:

        st.error(f"Prediction Error: {str(error)}")

        st.write("Error Type:", type(error).__name__)


  
=======
st.title("Pakistan ODI Cricket Score Predictor")

try:
    model = load_model(MODEL_PATH)
except Exception as exc:
    st.error(f"Failed to load model: {exc}")
    st.stop()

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

    submitted = st.form_submit_button("Predict Score")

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
            st.success(f"Predicted Score: {round(float(prediction), 2)}")
        except Exception as exc:
            st.error(f"Prediction failed: {exc}")
>>>>>>> 360a296ab5a458c2e2d042d0970ce9e4b1cf9b6f
