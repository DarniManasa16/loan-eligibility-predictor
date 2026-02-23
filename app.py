import pickle
import numpy as np
from flask import Flask, request, render_template

app = Flask(__name__)

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        gender = 1 if request.form["Gender"] == "Male" else 0
        married = 1 if request.form["Married"] == "Yes" else 0

        dependents = request.form["Dependents"]
        dependents = 3 if dependents == "3" else int(dependents)

        education = 1 if request.form["Education"] == "Graduate" else 0
        self_employed = 1 if request.form["Self_Employed"] == "Yes" else 0

        applicant_income = float(request.form["ApplicantIncome"])
        coapplicant_income = float(request.form["CoapplicantIncome"])
        loan_amount = float(request.form["LoanAmount"])
        loan_term = float(request.form["Loan_Amount_Term"])
        credit_history = float(request.form["Credit_History"])

        property_area_map = {
            "Rural": 0,
            "Semiurban": 1,
            "Urban": 2
        }
        property_area = property_area_map[request.form["Property_Area"]]

        features = [[
            gender, married, dependents, education,
            self_employed, applicant_income,
            coapplicant_income, loan_amount,
            loan_term, credit_history,
            property_area
        ]]

        prediction = model.predict(features)
        probability = model.predict_proba(features)[0][1]

        if prediction[0] == 1:
            result = "Loan Approved"
        else:
            result = "Loan Rejected"

        return render_template(
            "index.html",
            prediction_text=f"{result} (Approval Probability: {round(probability*100,2)}%)"
        )

    except Exception as e:
        return render_template("index.html", prediction_text="Invalid Input")

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)