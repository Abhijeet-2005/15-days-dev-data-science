"""Read the five EduInsight tables from their original CSV files."""

from pathlib import Path

import pandas as pd


RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
TABLES = ("studentInfo", "studentAssessment", "assessments", "courses", "studentRegistration")


def load_data(raw_dir=RAW_DIR):
    """Return a dictionary of DataFrames keyed by table name."""
    datasets = {}
    for name in TABLES:
        path = Path(raw_dir) / f"{name}.csv"
        if not path.is_file():
            raise FileNotFoundError(f"Missing OULAD file: {path}")
        datasets[name] = pd.read_csv(path)
    return datasets
