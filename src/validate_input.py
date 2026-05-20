"""Input validation utilities."""

REQUIRED_COLUMNS = ["patient_id", "polygenic_score", "disease_status"]


def validate_input(df):
    """Validate required columns and expected values."""
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    allowed = {0, 1}
    values = set(df["disease_status"].dropna().unique())

    if not values.issubset(allowed):
        raise ValueError("disease_status must contain 0 and 1 values only.")

    return True
