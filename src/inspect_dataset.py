
import pandas as pd

# Load dataset
data = pd.read_csv("dataset/creditcard.csv")

# Display first five rows
print("First 5 transactions:")
print(data.head())

# Display dataset size
print("\nDataset shape:")
print(data.shape)

# Display column names
print("\nColumns:")
print(data.columns)

# Count legitimate and fraudulent transactions
print("\nTransaction classes:")
print(data["Class"].value_counts())

# Check missing values
print("\nMissing values:")
print(data.isnull().sum().sum())
