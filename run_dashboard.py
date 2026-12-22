
import duckdb

con = duckdb.connect()

with open("dashboard.sql", "r") as file:
    sql_script = file.read()

# Execute each SQL statement separately
queries = [
    q.strip()
    for q in sql_script.split(";")
    if q.strip()
]

for i, query in enumerate(queries, start=1):

    print(f"\n========== DASHBOARD QUERY {i} ==========")

    result = con.execute(query).df()

    print(result.to_string(index=False))

con.close()
