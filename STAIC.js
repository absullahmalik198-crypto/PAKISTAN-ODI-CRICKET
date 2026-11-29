
const teams = [
    "Pakistan",
    "Australia",
    "India",
    "England",
    "New Zealand",
    "South Africa",
    "Sri Lanka",
    "Bangladesh",
    "Afghanistan",
    "West Indies"
];

const grounds = [
    "Lahore",
    "Karachi",
    "Rawalpindi",
    "Multan",
    "Lord's",
    "Melbourne",
    "Sydney",
    "Mumbai"
];

const countries = [
    "Pakistan",
    "Australia",
    "India",
    "England",
    "New Zealand",
    "South Africa",
    "Sri Lanka",
    "Bangladesh"
];

function fillDropdown(id, values) {

    const dropdown = document.getElementById(id);

    values.forEach(value => {

        const option = document.createElement("option");

        option.value = value;
        option.textContent = value;

        dropdown.appendChild(option);

    });
}

fillDropdown("team", teams);
fillDropdown("opponent", teams);
fillDropdown("ground", grounds);
fillDropdown("country", countries);

const yearDropdown = document.getElementById("year");

for (let year = 2000; year <= 2027; year++) {

    const option = document.createElement("option");

    option.value = year;
    option.textContent = year;

    yearDropdown.appendChild(option);

}

document.getElementById("prediction-form")
.addEventListener("submit", async function(event) {

    event.preventDefault();

    const input_data = {

        team: document.getElementById("team").value,

        opponent: document.getElementById("opponent").value,

        ground: document.getElementById("ground").value,

        country: document.getElementById("country").value,

        format: "ODI",

        year: Number(document.getElementById("year").value),

        overs: Number(document.getElementById("overs").value),

        run_rate: Number(document.getElementById("run_rate").value)

    };

    if (input_data.team === input_data.opponent) {

        document.getElementById("status").textContent =
            "Team and opponent must be different.";

        return;
    }

    document.getElementById("status").textContent =
        "Predicting runs...";

    try {

        const response = await fetch("/api/predict", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(input_data)

        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Prediction failed");
        }

        document.getElementById("prediction-value")
        .textContent = result.prediction;

        document.getElementById("result")
        .classList.remove("hidden");

        document.getElementById("status")
        .textContent = "Prediction completed!";

    } catch (error) {

        document.getElementById("status")
        .textContent = "Error: " + error.message;

    }

});
