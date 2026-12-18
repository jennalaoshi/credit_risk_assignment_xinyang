from pathlib import Path
import duckdb

db = duckdb.connect()
for table in ["borrowers", "loans", "clean_payments"]:
    db.execute(f"CREATE VIEW {table} AS SELECT * FROM read_csv_auto('data/{table}.csv')")
for path in sorted(Path("sql").glob("*.sql")):
    query = path.read_text()
    if any(line.strip() and not line.strip().startswith("--") for line in query.splitlines()):
        db.execute(query).show()
