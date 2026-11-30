
from pathlib import Path
import pickle
import pandas as pd
import streamlit as st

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

MODEL_PATH = Path(__file__).parent / "best_odi_model.pkl"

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
    "Ground",
    "Country",
    "Format",
    "Year",
    "Overs",
    "Run Rate",
]

# --------------------------------
# 4. APPLICATION TITLE
# --------------------------------

st.title("🏏 ODI CRICKET SCORE PREDICTOR")

st.write(
    "Predict the expected ODI cricket score "
    "using a trained Machine Learning model."
)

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


  