
from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# Load trained model and scaler
model = joblib.load("models/fraud_model.pkl")
scaler = joblib.load("models/scaler.pkl")

# Load dataset
data = pd.read_csv("dataset/creditcard.csv")


@app.route("/")
def home():
    return render_template("index.html", result=None)


@app.route("/predict", methods=["POST"])
def predict():

    # Get transaction ID entered by user
    transaction_id = int(request.form["transaction_id"])

    # Select transaction from dataset
    transaction = data.drop("Class", axis=1).iloc[[transaction_id]]

    # Scale Time and Amount
    transaction[["Time", "Amount"]] = scaler.transform(
        transaction[["Time", "Amount"]]
    )

    # Predict transaction
    prediction = model.predict(transaction)[0]

    # Set prediction result and style
    if prediction == 1:
        result = "FRAUDULENT TRANSACTION DETECTED!"
        result_type = "fraud"
    else:
        result = "TRANSACTION IS LEGITIMATE"
        result_type = "legitimate"

    # Display result on webpage
    return render_template(
        "index.html",
        result=result,
        transaction_id=transaction_id,
        result_type=result_type
    )


if __name__ == "__main__":
    app.run(debug=True)
