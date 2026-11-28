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

## 5. Data Processing & Validation

The ETL pipeline uses modular Python components to clean, validate, transform, and integrate academic data.

### Data Cleaning

The `transformation/clean_data.py` module performs:

- Validation of required columns and schema structure
- Removal of records with missing identifiers
- Detection and rejection of conflicting duplicate identifiers
- Removal of exact duplicate records
- Conversion of academic grades and numerical fields into numeric data types
- Removal of records with invalid or missing final grades
- Imputation of missing G1, G2, and absence values using the median
- Imputation of missing study-time values using the mode
- Validation of grade ranges (0–20), non-negative absences, and study-time categories (1–4)

### Data Integration

The pipeline also performs:

- Validation of JSON event timestamps and durations
- Aggregation of simulated learning-platform activity by course record
- Joining academic records with activity summaries
- Calculation of pass/fail indicators

A final grade of 10 or above is classified as passing.

### Data Quality

The original academic dataset contains 1,044 course records. The current pipeline retains all 1,044 records after cleaning.

Automated tests evaluate missing values, duplicates, invalid grades, missing schema columns, and conflicting identifiers.


## 6. Data Security, Privacy & Governance

The pipeline applies HMAC-SHA256 to pseudonymize course record identifiers using a secret key stored in the `STUDENT_HASH_KEY` environment variable.

The secret key is not hardcoded or committed to GitHub.

### Data Minimization

The protected analytical dataset contains 12 columns:

- record_id (HMAC-SHA256 pseudonym)
- subject
- school
- studytime
- failures
- absences
- G1
- G2
- G3
- total_events
- total_minutes
- passed

The age column is excluded from the protected dataset to reduce unnecessary personal information.

### Privacy Limitations

Pseudonymization does not guarantee complete anonymity. Combinations of retained attributes may still allow records to be distinguished or linked to individuals.

The original academic files, generated databases, processed records, and execution logs are excluded from GitHub through `.gitignore`.

### Secret Key Configuration

Before running the pipeline, configure a secret key in the terminal:

```bash
export STUDENT_HASH_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
```

The key must be configured in the current terminal session.

Do not commit the secret key to GitHub or include its value in screenshots.

For reproducible pseudonyms across multiple runs, securely retain and reuse the same key. Generating a new key changes the pseudonymized identifiers.

### Pipeline Logging

The orchestrator records:

- Pipeline start and completion timestamps
- Successful execution of individual stages
- Missing script errors
- Subprocess failures and exit codes
- Error messages and tracebacks

Execution logs are stored locally in `logs/pipeline.log`.
```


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

The project uses Python's built-in `unittest` framework to validate data quality, pipeline outputs, and cleaning logic.

### Run All Tests

```bash
python -m unittest discover -s tests -v
```

### Pipeline Validation Tests

The `tests/test_pipeline.py` module contains seven tests covering:

- Non-null record identifiers
- Unique record identifiers
- Valid academic grade ranges
- Non-negative event counts
- Non-negative activity durations
- Consistent record counts between Parquet and the warehouse
- Required analytical columns

### Data Cleaning Tests

The `tests/test_cleaning.py` module contains five additional tests covering:

- Missing-value imputation
- Exact duplicate removal
- Invalid final-grade removal
- Missing required-column detection
- Conflicting duplicate-identifier detection

### Error Handling Verification

The pipeline's error handling has also been manually verified using two controlled failure scenarios:

1. A missing pipeline script.
2. A Python script that raises a simulated ETL exception.

Both scenarios confirmed that the pipeline stops with a non-zero exit code and records the failure in `logs/pipeline.log`.

These two manual checks are separate from the 12 automated unit tests.

### Expected Result

When all automated tests pass, the test runner reports:

```text
Ran 12 tests

OK
```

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