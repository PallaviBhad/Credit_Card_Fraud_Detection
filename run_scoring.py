
import duckdb

con = duckdb.connect()

con.execute("""
CREATE TABLE scored_transactions AS
SELECT
    *,
    (CASE WHEN V14 < -4 THEN 1 ELSE 0 END
     + CASE WHEN V17 < -3 THEN 1 ELSE 0 END
     + CASE WHEN V12 < -4 THEN 1 ELSE 0 END
     + CASE WHEN V10 < -3 THEN 1 ELSE 0 END
    ) AS risk_points
FROM read_csv_auto('data/creditcard.csv');
""")

result = con.execute("""
SELECT
    risk_points,
    COUNT(*) AS total_transactions,
    SUM(Class) AS fraud_transactions
FROM scored_transactions
GROUP BY risk_points
ORDER BY risk_points;
""").df()

print(result)

con.close()
