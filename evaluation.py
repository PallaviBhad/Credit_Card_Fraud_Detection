
import duckdb

con = duckdb.connect()

# Load scored transactions
con.execute("""
CREATE OR REPLACE TABLE scored_transactions AS
SELECT *,
    (
        CASE WHEN V14 < -4 THEN 1 ELSE 0 END
        + CASE WHEN V17 < -3 THEN 1 ELSE 0 END
        + CASE WHEN V12 < -4 THEN 1 ELSE 0 END
        + CASE WHEN V10 < -3 THEN 1 ELSE 0 END
    ) AS risk_points
FROM read_csv_auto('data/creditcard.csv');
""")

# Calculate confusion matrix
result = con.execute("""
SELECT
    SUM(CASE
        WHEN Class = 1 AND risk_points >= 2
        THEN 1 ELSE 0 END) AS TP,

    SUM(CASE
        WHEN Class = 0 AND risk_points >= 2
        THEN 1 ELSE 0 END) AS FP,

    SUM(CASE
        WHEN Class = 1 AND risk_points < 2
        THEN 1 ELSE 0 END) AS FN,

    SUM(CASE
        WHEN Class = 0 AND risk_points < 2
        THEN 1 ELSE 0 END) AS TN

FROM scored_transactions;
""").fetchone()

TP, FP, FN, TN = result

precision = TP / (TP + FP)
recall = TP / (TP + FN)
f1 = 2 * precision * recall / (precision + recall)
accuracy = (TP + TN) / (TP + FP + FN + TN)

print("\n===== FRAUD MODEL EVALUATION =====")

print("True Positives:", TP)
print("False Positives:", FP)
print("False Negatives:", FN)
print("True Negatives:", TN)

print("\n===== PERFORMANCE METRICS =====")

print(f"Precision: {precision * 100:.2f}%")
print(f"Recall:    {recall * 100:.2f}%")
print(f"F1 Score:  {f1 * 100:.2f}%")
print(f"Accuracy:  {accuracy * 100:.2f}%")

con.close()
