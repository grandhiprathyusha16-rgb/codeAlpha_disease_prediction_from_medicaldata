from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__, template_folder="templates", static_folder="static")

# Load the trained model
model = joblib.load("model/heart_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Read values from the form
        features = [
            float(request.form["age"]),
            float(request.form["sex"]),
            float(request.form["cp"]),
            float(request.form["trestbps"]),
            float(request.form["chol"]),
            float(request.form["fbs"]),
            float(request.form["restecg"]),
            float(request.form["thalach"]),
            float(request.form["exang"]),
            float(request.form["oldpeak"]),
            float(request.form["slope"]),
            float(request.form["ca"]),
            float(request.form["thal"])
        ]

        # Create DataFrame
        input_data = pd.DataFrame([features], columns=[
            "age",
            "sex",
            "cp",
            "trestbps",
            "chol",
            "fbs",
            "restecg",
            "thalach",
            "exang",
            "oldpeak",
            "slope",
            "ca",
            "thal"
        ])

        # Predict
        prediction = model.predict(input_data)[0]

        if prediction == 1:
            result = "⚠️ Heart Disease Detected"
        else:
            result = "✅ No Heart Disease"

        return render_template("result.html", prediction=result)

    except Exception as e:
        return f"Error: {e}"

if __name__ == "__main__":
    app.run(debug=True)