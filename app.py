from flask import Flask, render_template, request

app = Flask(__name__)

def health_triage(name, age, temperature, days_unwell, cough, breathing_difficulty, chest_pain):
    if breathing_difficulty == "yes" or chest_pain == "yes" or temperature >= 39.0:
        return f"High risk: {name}, you should seek immediate medical attention."
    
    elif (
        (temperature >= 38.0 and temperature < 38.9)
        or cough == "yes"
        or days_unwell >= 3
        or (age >= 60 and temperature >= 37.5)
    ):
        return f"Moderate risk: {name}, monitor your symptoms and consider consulting a healthcare provider."
    
    else:
        return f"Low risk: {name}, rest, hydrate, and continue to monitor your health."

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        try:
            name = request.form["name"].strip()
            age = int(request.form["age"])
            temperature = float(request.form["temperature"])
            days_unwell = int(request.form["days_unwell"])
            cough = request.form["cough"]
            breathing_difficulty = request.form["breathing_difficulty"]
            chest_pain = request.form["chest_pain"]

            if age < 0 or temperature < 30 or temperature > 45:
                raise ValueError("Invalid medical values")

            result = health_triage(
                name, age, temperature, days_unwell,
                cough, breathing_difficulty, chest_pain
            )

        except ValueError:
            error = "Please enter valid numeric values."
        except Exception:
            error = "Something went wrong. Please try again."

    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    app.run(debug=True)
