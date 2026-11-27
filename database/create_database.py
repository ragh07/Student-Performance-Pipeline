
import sqlite3
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
DB_DIR = BASE_DIR / "data" / "database"

DB_DIR.mkdir(parents=True, exist_ok=True)

# Read original CSV datasets
math = pd.read_csv(RAW_DIR / "student-mat.csv", sep=";")
portuguese = pd.read_csv(RAW_DIR / "student-por.csv", sep=";")

# Add subject information
math["subject"] = "Mathematics"
portuguese["subject"] = "Portuguese"

# Create a unique record ID for each subject record
math.insert(0, "record_id", ["MAT_" + str(i) for i in range(1, len(math) + 1)])
portuguese.insert(0, "record_id", ["POR_" + str(i) for i in range(1, len(portuguese) + 1)])

# Connect to SQLite database
db_path = DB_DIR / "students.db"

with sqlite3.connect(db_path) as conn:
    math.to_sql("mathematics", conn, if_exists="replace", index=False)
    portuguese.to_sql("portuguese", conn, if_exists="replace", index=False)

    print("Database created successfully!")

    for table in ["mathematics", "portuguese"]:
        count = conn.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]
        print(f"{table}: {count} records")
