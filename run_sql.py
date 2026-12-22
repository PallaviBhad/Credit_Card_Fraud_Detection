
import duckdb

con = duckdb.connect()

with open("exploration.sql", "r") as file:
    sql_script = file.read()

# Split and execute individual queries
queries = [
    q.strip()
    for q in sql_script.split(";")
    if q.strip()
]

for i, query in enumerate(queries, start=1):
    print(f"\n========== QUERY {i} ==========")
    print(con.execute(query).df().to_string(index=False))
