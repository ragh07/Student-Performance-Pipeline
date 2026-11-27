
import pandas as pd

# Load datasets
math = pd.read_csv("data/raw/student-mat.csv", sep=";")
portuguese = pd.read_csv("data/raw/student-por.csv", sep=";")

# Check data quality for each dataset
for name, df in [("Mathematics", math), ("Portuguese", portuguese)]:

    print(f"\n===== {name} =====")

    # Number of rows and columns
    print("Shape:", df.shape)

    # Missing values
    print("Missing values:", df.isnull().sum().sum())

    # Duplicate rows
    print("Duplicate rows:", df.duplicated().sum())

    # Data types
    print("\nColumn types:")
    print(df.dtypes)

    # Validate final grades
    invalid_grades = (~df["G3"].between(0, 20)).sum()
    print("\nInvalid final grades:", invalid_grades)
