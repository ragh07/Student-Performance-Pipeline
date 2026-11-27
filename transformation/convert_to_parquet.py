
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_PATH = (
    BASE_DIR / "data" / "processed" /
    "student_performance_safe.csv"
)

OUTPUT_PATH = (
    BASE_DIR / "data" / "processed" /
    "student_performance.parquet"
)

# Read protected data
df = pd.read_csv(INPUT_PATH)

# Convert to compressed Parquet
df.to_parquet(
    OUTPUT_PATH,
    engine="pyarrow",
    compression="snappy",
    index=False
)

# Read Parquet to verify
verified_df = pd.read_parquet(OUTPUT_PATH)

print("Parquet conversion completed!")
print("Records:", len(verified_df))
print("Columns:", len(verified_df.columns))

csv_size = INPUT_PATH.stat().st_size
parquet_size = OUTPUT_PATH.stat().st_size

print("CSV size:", csv_size, "bytes")
print("Parquet size:", parquet_size, "bytes")
