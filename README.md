
# Credit Card Fraud Detection

## Project Overview
This project uses Machine Learning to identify fraudulent credit card transactions and distinguish them from legitimate transactions.

The system is built using the Random Forest classification algorithm and a Flask web application.
## Application Screenshot

![Credit Card Fraud Detection App](screenshots/fraud_detection.png)
## Objectives
- Detect fraudulent credit card transactions.
- Classify transactions as legitimate or fraudulent.
- Handle imbalanced transaction data.
- Evaluate model performance using Precision, Recall, and F1-score.
- Provide a simple web interface for transaction prediction.

## Dataset
Dataset: Kaggle Credit Card Fraud Detection

Dataset Link:
https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

Total Transactions: 284,807

Legitimate Transactions: 284,315

Fraudulent Transactions: 492

Target Column: Class

- 0 = Legitimate Transaction
- 1 = Fraudulent Transaction

## Technologies Used
- Python
- Pandas
- Scikit-learn
- Random Forest
- Joblib
- Flask
- HTML
- CSS

## Machine Learning Algorithm
Random Forest Classifier

Class imbalance is handled using:

class_weight="balanced"

## Model Evaluation

| Metric | Fraud Class |
|---|---:|
| Precision | 91% |
| Recall | 79% |
| F1-score | 84% |

Overall Accuracy: Approximately 100% (rounded)

## Project Structure

Credit_Card_Fraud_Detection/

- dataset/
- models/
- src/
- templates/
- static/
- app.py
- requirements.txt
- .gitignore
- README.md

## How to Run

1. Install Python.
2. Download the dataset from Kaggle.
3. Place creditcard.csv inside the dataset folder.
4. Install the required libraries:

   pip install -r requirements.txt

5. Run the Flask application:

   python app.py

6. Open your browser and visit:

   http://127.0.0.1:5000

7. Enter a transaction ID and click Check Transaction.

## Features
- Fraudulent transaction detection.
- Legitimate transaction identification.
- Random Forest based prediction.
- Interactive Flask web interface.
- Dataset transaction selection.
- Model evaluation using classification metrics.

## Disclaimer
This project is developed for educational and internship purposes. It is not intended for real-world financial decision-making without further validation.
