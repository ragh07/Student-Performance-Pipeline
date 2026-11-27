
import hashlib
import hmac
import os
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_PATH = BASE_DIR / "data" / "processed" / "student_performance.csv"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "student_performance_safe.csv"

# Read secret key from environment
secret = os.environ.get("STUDENT_HASH_KEY")

if not secret:
    raise ValueError(
        "STUDENT_HASH_KEY is missing. Set it before running."
    )

secret_key = secret.encode("utf-8")

# Load transformed records
df = pd.read_csv(INPUT_PATH)

# Protect record identifiers using HMAC
def protect_id(value):
    return hmac.new(
        secret_key,
        str(value).encode("utf-8"),
        hashlib.sha256
    ).hexdigest()

df["record_id"] = df["record_id"].apply(protect_id)

# Select analytical columns
safe_columns = [
    "record_id",
    "subject",
    "school",
    "age",
    "studytime",
    "failures",
    "absences",
    "G1",
    "G2",
    "G3",
    "total_events",
    "total_minutes",
    "passed"
]

df_safe = df[safe_columns].copy()
df_safe.to_csv(OUTPUT_PATH, index=False)

print("Data protection completed!")
print("Safe records:", len(df_safe))
print("Safe columns:", len(df_safe.columns))

