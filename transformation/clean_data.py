
import pandas as pd


def clean_academic_data(df):
    """Clean and validate academic course records."""

    df = df.copy()

    required_columns = [
        "record_id", "subject",
        "G1", "G2", "G3",
        "absences", "studytime"
    ]

    # Check schema
    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    # Remove records without an identifier
    df = df.dropna(subset=["record_id"])

    # Reject conflicting duplicate identifiers
    conflicts = df[
        df.duplicated(subset=["record_id"], keep=False)
    ]

    if not conflicts.empty:
        conflicting_groups = conflicts.groupby("record_id")
        for record_id, group in conflicting_groups:
            if len(group.drop_duplicates()) > 1:
                raise ValueError(
                    f"Conflicting duplicate ID: {record_id}"
                )

    # Remove exact duplicates
    df = df.drop_duplicates(subset=["record_id"])

    # Convert numerical fields
    numeric_columns = [
        "G1", "G2", "G3",
        "absences", "studytime"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

    # Keep valid final grades only
    df = df.dropna(subset=["G3"])
    df = df[df["G3"].between(0, 20)]

    # Fill missing intermediate grades
    for col in ["G1", "G2"]:
        df[col] = df[col].fillna(df[col].median())

    # Fill missing absences with median
    df["absences"] = df["absences"].fillna(
        df["absences"].median()
    )

    # Fill missing studytime with mode
    if df["studytime"].isna().any():
        mode = df["studytime"].mode()
        df["studytime"] = df["studytime"].fillna(
            mode.iloc[0] if not mode.empty else 1
        )

    # Validate numerical ranges
    df = df[
        df["G1"].between(0, 20)
        & df["G2"].between(0, 20)
        & (df["absences"] >= 0)
        & df["studytime"].between(1, 4)
    ].copy()

    return df.reset_index(drop=True)
