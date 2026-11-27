
import subprocess
import sys
import logging
from pathlib import Path
from datetime import datetime

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Create logs directory
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

# Configure logging
logging.basicConfig(
    filename=LOG_DIR / "pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Pipeline execution order
pipeline_steps = [
    ("Create Database", "database/create_database.py"),
    ("Check Data Quality", "ingestion/check_quality.py"),
    ("Generate JSON Events", "ingestion/generate_events.py"),
    ("Transform Data", "transformation/transform_data.py"),
    ("Protect Data", "security/protect_data.py"),
    ("Convert to Parquet", "transformation/convert_to_parquet.py"),
    ("Create Data Warehouse", "database/create_warehouse.py")
]

def run_pipeline():
    start_time = datetime.now()

    print("\nStarting Student Performance Pipeline...\n")
    logging.info("Pipeline started")

    for step_name, script_path in pipeline_steps:
        print(f"Running: {step_name}")

        try:
            subprocess.run(
                [sys.executable, str(BASE_DIR / script_path)],
                cwd=BASE_DIR,
                check=True
            )

            logging.info("%s completed successfully", step_name)
            print(f"Completed: {step_name}\n")

        except subprocess.CalledProcessError:
            logging.exception("%s failed", step_name)
            print(f"Pipeline stopped at: {step_name}")
            sys.exit(1)

    duration = (datetime.now() - start_time).total_seconds()

    logging.info("Pipeline completed in %.2f seconds", duration)

    print("Pipeline completed successfully!")
    print(f"Execution time: {duration:.2f} seconds")

if __name__ == "__main__":
    run_pipeline()
