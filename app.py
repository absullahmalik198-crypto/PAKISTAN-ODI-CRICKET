from pathlib import Path
import pickle
from flask import Flask, jsonify, render_template, request
import pandas as pd

app = Flask(__name__)

MODEL_PATH = Path(__file__).parent / "best_odi_model.pkl"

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

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json(force=True)

        input_data = {
            "Team": data.get("team"),
            "Opponent": data.get("opponent"),
            "Ground": data.get("ground"),
            "Country": data.get("country"),
            "Format": "ODI",
            "Year": int(data.get("year")),
            "Overs": int(data.get("overs")),
            "Run Rate": float(data.get("run_rate", 0)),
        }

        input_df = pd.DataFrame([input_data], columns=FEATURE_COLUMNS)
        prediction = model.predict(input_df)[0]

        return jsonify({"prediction": round(float(prediction), 2)})

    except Exception as error:
        return jsonify({
            "error": str(error),
            "error_type": type(error).__name__,
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8502, debug=False, use_reloader=False)