# 🎓 Student Performance Data Pipeline

## 1. Project Overview

This project implements an end-to-end Data Engineering pipeline to process, validate, transform, protect, and analyze academic performance data.

The pipeline integrates CSV files, a SQLite database, and simulated JSON learning-platform events. It produces compressed Parquet files, loads analytical records into a SQLite Data Warehouse, and visualizes key performance indicators through an interactive Streamlit dashboard.

## 2. Technologies Used

- **Python** — Pipeline development and automation
- **Pandas** — Data processing and transformation
- **SQLite** — Relational database and analytical warehouse
- **JSON / CSV** — Data ingestion formats
- **Apache Parquet & PyArrow** — Columnar storage and compression
- **Streamlit** — Interactive dashboard
- **Plotly** — Data visualization
- **Unittest** — Automated testing
- **Logging** — Pipeline execution monitoring

## 3. Data Sources

The academic data originates from the UCI Machine Learning Repository's Student Performance dataset.

Dataset: https://archive.ics.uci.edu/dataset/320/student+performance

The project uses:

1. **CSV:** Original Mathematics and Portuguese academic records.
2. **SQLite:** A relational database created from the original CSV records.
3. **JSON:** Synthetic learning-platform activity events generated for demonstration purposes.

The SQLite academic data is derived from the CSV source rather than collected independently. JSON events are simulated and do not represent real student activity.

The combined dataset contains 1,044 course records. These are not necessarily 1,044 unique students.

## 4. Pipeline Architecture

```text
CSV Academic Data
       |
       v
SQLite Operational Database
       |
       +---- Synthetic JSON Events
       |
       v
Data Quality Validation
       |
       v
ETL: Cleaning, Aggregation & Joining
       |
       v
Data Protection & Column Selection
       |
       v
Compressed Parquet Storage
       |
       v
SQLite Data Warehouse
       |
       v
Streamlit Dashboard
```

## 5. Data Processing

The ETL pipeline performs:

- Validation of required academic columns
- Removal of duplicate record identifiers
- Validation of final grades within the 0–20 range
- Cleaning of invalid JSON event timestamps and durations
- Aggregation of learning-platform activity
- Joining academic records with simulated activity summaries
- Calculation of pass/fail indicators

A final grade of 10 or above is classified as passing.

## 6. Data Privacy

The pipeline uses HMAC-SHA256 with a secret key stored in an environment variable (`STUDENT_HASH_KEY`) to pseudonymize course record identifiers.

The secret key is never hardcoded in the source code.

Only selected analytical columns are retained in the processed dataset.

HMAC improves identifier protection but does not guarantee complete anonymization. Raw data, processed student-level records, generated databases, and logs are excluded from the public GitHub repository.

To run the pipeline, users must configure `STUDENT_HASH_KEY` in their local environment.

## 7. Data Warehouse

The processed Parquet dataset is loaded into a SQLite analytical warehouse.

The warehouse supports analysis of:

- Academic course-record counts
- Average final grades
- Pass rates
- Student absences
- Study-time categories
- Simulated learning-platform activity

## 8. Dashboard

The Streamlit dashboard provides:

- Interactive subject filtering
- Total course records
- Average final grade
- Pass rate
- Average absences
- Grade distributions
- Study-time and grade comparisons
- Absence and grade relationships

## 9. Installation

Create and activate a Python virtual environment.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Download the UCI Student Performance dataset and place `student-mat.csv` and `student-por.csv` inside `data/raw/`.

The original files use semicolon-separated values.

## 10. Run the Pipeline

```bash
python run_pipeline.py
```

This command executes data ingestion preparation, validation, synthetic event generation, transformation, data protection, Parquet conversion, and warehouse creation.

## 11. Run the Dashboard

```bash
python -m streamlit run dashboard/app.py
```

Open the local address displayed in the terminal, typically `http://localhost:8501`.

## 12. Automated Testing

```bash
python -m unittest discover -s tests -v
```

The project includes seven automated checks covering record identifiers, grade ranges, activity values, required columns, and warehouse record counts.

## 13. Example Results

| Metric | Mathematics | Portuguese |
|---|---:|---:|
| Course Records | 395 | 649 |
| Average Final Grade | 10.42 | 11.91 |
| Pass Rate | 67.09% | 84.59% |

The results are descriptive and should not be interpreted as evidence of causation.

## 14. Limitations

- The relational source is derived from the original CSV dataset.
- JSON learning activities are simulated.
- Course records are not necessarily unique students.
- Hashing alone does not fully anonymize the records.
- The pipeline uses a local script-based orchestrator rather than a distributed scheduling platform.

## 15. Project Status

The project includes an operational data pipeline, analytical warehouse, interactive dashboard, execution logging, and automated validation tests.