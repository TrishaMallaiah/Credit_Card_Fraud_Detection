import pandas as pd
import joblib

# Load saved model and scaler
model = joblib.load("models/fraud_model.pkl")
scaler = joblib.load("models/scaler.pkl")

# Load dataset
data = pd.read_csv("dataset/creditcard.csv")

# Select one transaction
transaction = data.drop("Class", axis=1).iloc[[0]]

# Scale Time and Amount
transaction[["Time", "Amount"]] = scaler.transform(
    transaction[["Time", "Amount"]]
)

# Predict transaction
prediction = model.predict(transaction)

if prediction[0] == 1:
    print("Fraudulent Transaction Detected!")
else:
    print("Legitimate Transaction")

# Display actual class
print("Actual Class:", data["Class"].iloc[0])