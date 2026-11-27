
import sqlite3
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

PARQUET_PATH = (
    BASE_DIR / "data" / "processed" /
    "student_performance.parquet"
)

WAREHOUSE_DIR = BASE_DIR / "data" / "warehouse"
WAREHOUSE_DIR.mkdir(parents=True, exist_ok=True)

WAREHOUSE_PATH = WAREHOUSE_DIR / "student_warehouse.db"

# Extract processed data from Parquet
df = pd.read_parquet(PARQUET_PATH)

# Load data into SQLite warehouse
with sqlite3.connect(WAREHOUSE_PATH) as conn:

    df.to_sql(
        "student_performance",
        conn,
        if_exists="replace",
        index=False
    )

    # Create an index for analytical queries
    conn.execute("""
        CREATE INDEX IF NOT EXISTS idx_subject
        ON student_performance(subject)
    """)

    # Verify stored records
    count = conn.execute(
        "SELECT COUNT(*) FROM student_performance"
    ).fetchone()[0]

    # Calculate subject-level KPIs
    results = conn.execute("""
        SELECT
            subject,
            COUNT(*) AS total_records,
            ROUND(AVG(G3), 2) AS average_grade,
            ROUND(100.0 * AVG(
                CASE WHEN G3 >= 10 THEN 1.0 ELSE 0.0 END
            ), 2) AS pass_rate
        FROM student_performance
        GROUP BY subject
    """).fetchall()

print("Data Warehouse created successfully!")
print("Total records:", count)

for subject, total, avg_grade, pass_rate in results:
    print(
        f"{subject}: {total} records | "
        f"Average grade: {avg_grade} | "
        f"Pass rate: {pass_rate}%"
    )

print("Saved to:", WAREHOUSE_PATH)
