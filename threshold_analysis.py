
import duckdb

con = duckdb.connect()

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

result = con.execute("""
WITH thresholds AS (
    SELECT 1 AS threshold
    UNION ALL SELECT 2
    UNION ALL SELECT 3
    UNION ALL SELECT 4
),
metrics AS (
    SELECT
        t.threshold,

        SUM(CASE
            WHEN s.Class = 1
            AND s.risk_points >= t.threshold
            THEN 1 ELSE 0 END) AS TP,

        SUM(CASE
            WHEN s.Class = 0
            AND s.risk_points >= t.threshold
            THEN 1 ELSE 0 END) AS FP,

        SUM(CASE
            WHEN s.Class = 1
            AND s.risk_points < t.threshold
            THEN 1 ELSE 0 END) AS FN

    FROM thresholds t
    CROSS JOIN scored_transactions s
    GROUP BY t.threshold
)
SELECT
    threshold,
    TP,
    FP,
    FN,

    ROUND(
        TP * 100.0 / NULLIF(TP + FP, 0), 2
    ) AS precision_pct,

    ROUND(
        TP * 100.0 / NULLIF(TP + FN, 0), 2
    ) AS recall_pct,

    ROUND(
        2.0 * TP / NULLIF(2 * TP + FP + FN, 0) * 100,
        2
    ) AS f1_pct

FROM metrics
ORDER BY threshold;
""").df()

print("\n===== THRESHOLD COMPARISON =====")
print(result.to_string(index=False))

con.close()
