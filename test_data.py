
import duckdb

# Connect to DuckDB
con = duckdb.connect("fraud_analysis.duckdb")

# Read first 5 transactions
df = con.execute("""
    SELECT *
    FROM read_csv_auto('data/creditcard.csv')
    LIMIT 5
""").df()

print("FIRST 5 TRANSACTIONS")
print(df)

# Count total transactions
result = con.execute("""
    SELECT COUNT(*) AS total_transactions
    FROM read_csv_auto('data/creditcard.csv')
""").df()

print("\nTOTAL TRANSACTIONS")
print(result)

# Check columns and data types
print("\nDATASET STRUCTURE")
print(con.execute("""
    DESCRIBE
    SELECT * FROM read_csv_auto('data/creditcard.csv')
""").df())
