
import sqlite3
import unittest
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

PARQUET_PATH = (
    BASE_DIR / "data" / "processed" /
    "student_performance.parquet"
)

WAREHOUSE_PATH = (
    BASE_DIR / "data" / "warehouse" /
    "student_warehouse.db"
)


class TestStudentPipeline(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.df = pd.read_parquet(PARQUET_PATH)

    def test_no_missing_record_ids(self):
        self.assertFalse(
            self.df["record_id"].isna().any()
        )

    def test_unique_record_ids(self):
        self.assertTrue(
            self.df["record_id"].is_unique
        )

    def test_valid_grades(self):
        self.assertTrue(
            self.df["G3"].between(0, 20).all()
        )

    def test_valid_activity_counts(self):
        self.assertTrue(
            (self.df["total_events"] >= 0).all()
        )

    def test_valid_activity_duration(self):
        self.assertTrue(
            (self.df["total_minutes"] >= 0).all()
        )

    def test_warehouse_matches_parquet(self):
        with sqlite3.connect(WAREHOUSE_PATH) as conn:
            count = conn.execute(
                "SELECT COUNT(*) FROM student_performance"
            ).fetchone()[0]

        self.assertEqual(count, len(self.df))

    def test_expected_columns(self):
        required_columns = {
            "record_id",
            "subject",
            "G3",
            "absences",
            "passed"
        }

        self.assertTrue(
            required_columns.issubset(self.df.columns)
        )


if __name__ == "__main__":
    unittest.main()
