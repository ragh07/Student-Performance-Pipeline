
import sys
import unittest
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR / "transformation"))

from clean_data import clean_academic_data


class TestDataCleaning(unittest.TestCase):

    def setUp(self):
        self.data = pd.DataFrame({
            "record_id": ["MAT_1", "MAT_2", "MAT_3"],
            "subject": ["Mathematics"] * 3,
            "G1": [12, None, 15],
            "G2": [11, 13, None],
            "G3": [14, 16, 10],
            "absences": [2, None, 5],
            "studytime": [2, None, 3]
        })

    def test_missing_values_are_filled(self):
        result = clean_academic_data(self.data)
        self.assertFalse(
            result[["G1", "G2", "absences", "studytime"]]
            .isna().any().any()
        )

    def test_exact_duplicates_are_removed(self):
        duplicated = pd.concat(
            [self.data, self.data.iloc[[0]]],
            ignore_index=True
        )
        result = clean_academic_data(duplicated)
        self.assertEqual(len(result), 3)

    def test_invalid_final_grade_is_removed(self):
        invalid = self.data.copy()
        invalid.loc[0, "G3"] = 25
        result = clean_academic_data(invalid)
        self.assertEqual(len(result), 2)

    def test_missing_column_raises_error(self):
        invalid = self.data.drop(columns=["G3"])
        with self.assertRaises(ValueError):
            clean_academic_data(invalid)

    def test_conflicting_duplicates_raise_error(self):
        invalid = self.data.copy()
        conflicting = invalid.iloc[[0]].copy()
        conflicting["G3"] = 5

        invalid = pd.concat(
            [invalid, conflicting],
            ignore_index=True
        )

        with self.assertRaises(ValueError):
            clean_academic_data(invalid)


if __name__ == "__main__":
    unittest.main()
