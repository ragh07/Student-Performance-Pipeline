
import json
import sqlite3
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "database" / "students.db"
JSON_PATH = BASE_DIR / "data" / "events" / "student_events.json"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Extract data from SQLite
with sqlite3.connect(DB_PATH) as conn:
    math = pd.read_sql_query(
        "SELECT * FROM mathematics", conn
    )
    portuguese = pd.read_sql_query(
        "SELECT * FROM portuguese", conn
    )

# 2. Extract JSON events
with open(JSON_PATH, "r", encoding="utf-8") as file:
    events = pd.DataFrame(json.load(file))

# 3. Combine academic records
students = pd.concat(
    [math, portuguese],
    ignore_index=True
)

# 4. Validate required columns
required = {"record_id", "subject", "G1", "G2", "G3", "absences"}

if not required.issubset(students.columns):
    raise ValueError("Missing required academic columns")

# 5. Remove duplicates and invalid grades
students = students.drop_duplicates(subset=["record_id"])
students = students.dropna(subset=["record_id", "G3"])
students = students[students["G3"].between(0, 20)].copy()

# 6. Clean and summarize events
events = events.drop_duplicates(subset=["event_id"])
events["timestamp"] = pd.to_datetime(
    events["timestamp"], errors="coerce"
)
events["duration_minutes"] = pd.to_numeric(
    events["duration_minutes"], errors="coerce"
)

events = events.dropna(
    subset=["record_id", "timestamp", "duration_minutes"]
)
events = events[events["duration_minutes"] >= 0]

event_summary = events.groupby("record_id").agg(
    total_events=("event_id", "count"),
    total_minutes=("duration_minutes", "sum")
).reset_index()

# 7. Merge academic records with activity summaries
final_data = students.merge(
    event_summary,
    on="record_id",
    how="left",
    validate="one_to_one"
)

final_data["total_events"] = (
    final_data["total_events"].fillna(0).astype(int)
)
final_data["total_minutes"] = (
    final_data["total_minutes"].fillna(0)
)

# 8. Add performance indicator
final_data["passed"] = final_data["G3"] >= 10

# 9. Save processed data
output_path = OUTPUT_DIR / "student_performance.csv"
final_data.to_csv(output_path, index=False)

print("ETL completed successfully!")
print("Processed records:", len(final_data))
print("Columns:", len(final_data.columns))
print("Saved to:", output_path)
