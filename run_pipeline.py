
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
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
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

        script = BASE_DIR / script_path

        if not script.is_file():
            message = f"Script not found: {script_path}"
            logging.error("%s - %s", step_name, message)
            print(f"ERROR: {message}")
            return 1

        try:
            result = subprocess.run(
                [sys.executable, str(script)],
                cwd=BASE_DIR,
                capture_output=True,
                text=True,
                check=True
            )

            # Display normal output
            if result.stdout:
                print(result.stdout, end="")

            # Log warnings and diagnostic output
            if result.stderr:
                logging.warning(
                    "%s stderr:\n%s",
                    step_name,
                    result.stderr
                )
                print(result.stderr, file=sys.stderr, end="")

            logging.info(
                "%s completed successfully",
                step_name
            )

            print(f"Completed: {step_name}\n")

        except subprocess.CalledProcessError as error:
            logging.error(
                "Pipeline failed at: %s (exit code: %s)",
                step_name,
                error.returncode
            )

            if error.stdout:
                logging.error(
                    "Output before failure:\n%s",
                    error.stdout
                )
                print(error.stdout, end="")

            if error.stderr:
                logging.error(
                    "Error details:\n%s",
                    error.stderr
                )
                print(
                    error.stderr,
                    file=sys.stderr,
                    end=""
                )

            print(f"Pipeline stopped at: {step_name}")
            return 1

        except OSError:
            logging.exception(
                "Unable to execute: %s",
                step_name
            )
            print(f"Unable to execute: {step_name}")
            return 1

    duration = (datetime.now() - start_time).total_seconds()

    logging.info(
        "Pipeline completed in %.2f seconds",
        duration
    )

    print("Pipeline completed successfully!")
    print(f"Execution time: {duration:.2f} seconds")

    return 0


if __name__ == "__main__":
    sys.exit(run_pipeline())

