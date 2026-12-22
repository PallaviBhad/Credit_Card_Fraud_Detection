
import pandas as pd
import matplotlib.pyplot as plt
import duckdb
from pathlib import Path

# Create output folder
Path("outputs").mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv("data/creditcard.csv")

print("Dataset loaded successfully!")
print("Shape:", df.shape)

# Create risk scores
df["risk_points"] = (
    (df["V14"] < -4).astype(int)
    + (df["V17"] < -3).astype(int)
    + (df["V12"] < -4).astype(int)
    + (df["V10"] < -3).astype(int)
)

# Create risk categories
df["risk_category"] = pd.cut(
    df["risk_points"],
    bins=[-1, 1, 2, 4],
    labels=["Low Risk", "Medium Risk", "High Risk"]
)

# =====================================
# CHART 1: Normal vs Fraud Distribution
# =====================================

class_counts = df["Class"].value_counts().sort_index()

plt.figure(figsize=(8, 5))

plt.bar(
    ["Normal", "Fraud"],
    class_counts.values
)

plt.title("Normal vs Fraud Transactions")
plt.xlabel("Transaction Type")
plt.ylabel("Number of Transactions")

plt.tight_layout()
plt.savefig("outputs/01_transaction_distribution.png")
plt.show()


# =====================================
# CHART 2: Fraud Rate by Amount
# =====================================

df["amount_band"] = pd.cut(
    df["Amount"],
    bins=[-0.01, 1, 10, 100, 500, float("inf")],
    labels=["Under $1", "$1-$9", "$10-$99",
            "$100-$499", "$500+"],
    right=False
)

amount_analysis = df.groupby(
    "amount_band", observed=False
)["Class"].mean() * 100

plt.figure(figsize=(9, 5))

plt.bar(
    amount_analysis.index.astype(str),
    amount_analysis.values
)

plt.title("Fraud Rate by Transaction Amount")
plt.xlabel("Transaction Amount")
plt.ylabel("Fraud Rate (%)")

plt.tight_layout()
plt.savefig("outputs/02_fraud_by_amount.png")
plt.show()


# =====================================
# CHART 3: Fraud Rate by Risk Category
# =====================================

risk_analysis = df.groupby(
    "risk_category", observed=False
)["Class"].mean() * 100

plt.figure(figsize=(8, 5))

plt.bar(
    risk_analysis.index.astype(str),
    risk_analysis.values
)

plt.title("Fraud Rate by Risk Category")
plt.xlabel("Risk Category")
plt.ylabel("Fraud Rate (%)")

plt.tight_layout()
plt.savefig("outputs/03_fraud_by_risk.png")
plt.show()


# =====================================
# CHART 4: Confusion Matrix
# =====================================

threshold = 2

actual = df["Class"]
predicted = (df["risk_points"] >= threshold).astype(int)

tp = ((actual == 1) & (predicted == 1)).sum()
fp = ((actual == 0) & (predicted == 1)).sum()
fn = ((actual == 1) & (predicted == 0)).sum()
tn = ((actual == 0) & (predicted == 0)).sum()

matrix = [
    [tn, fp],
    [fn, tp]
]

plt.figure(figsize=(7, 5))

plt.imshow(matrix)

plt.xticks([0, 1], ["Predicted Normal", "Predicted Fraud"])
plt.yticks([0, 1], ["Actual Normal", "Actual Fraud"])

for i in range(2):
    for j in range(2):
        plt.text(
            j, i, f"{matrix[i][j]:,}",
            ha="center",
            va="center",
            fontsize=12
        )

plt.title("Fraud Detection Confusion Matrix")

plt.tight_layout()
plt.savefig("outputs/04_confusion_matrix.png")
plt.show()


# =====================================
# FINAL SUMMARY
# =====================================

print("\n===== MODEL PERFORMANCE =====")

precision = tp / (tp + fp)
recall = tp / (tp + fn)
f1 = 2 * precision * recall / (precision + recall)

print(f"Precision: {precision * 100:.2f}%")
print(f"Recall: {recall * 100:.2f}%")
print(f"F1 Score: {f1 * 100:.2f}%")

print("\nAll charts saved in the outputs folder.")

