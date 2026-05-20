"""Data loading utilities for PRS Recognition Gap Monitor."""

from pathlib import Path
import pandas as pd


def load_patient_data(input_path: str) -> pd.DataFrame:
    """Load patient-level data from CSV or Excel."""
    path = Path(input_path)

    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    if path.suffix.lower() == ".csv":
        return pd.read_csv(path)

    if path.suffix.lower() in [".xlsx", ".xls"]:
        return pd.read_excel(path)

    raise ValueError("Input file must be CSV, XLSX, or XLS.")
