"""Read the original SalesScope workbook one worksheet at a time."""

from pathlib import Path

import pandas as pd


WORKBOOK = Path(__file__).resolve().parents[1] / "data" / "raw" / "online_retail_II.xlsx"


def workbook_path():
    """Return the path to the bundled workbook after checking it exists."""
    if not WORKBOOK.is_file():
        raise FileNotFoundError(f"Missing workbook: {WORKBOOK}. See data/DATASET.md.")
    return WORKBOOK


def worksheet_names():
    """List the worksheets in their original order."""
    with pd.ExcelFile(workbook_path(), engine="openpyxl") as workbook:
        return workbook.sheet_names


def load_sheet(sheet_name):
    """Read a single full worksheet by its original name."""
    if not isinstance(sheet_name, str):
        raise TypeError("Provide one worksheet name as a string.")
    return pd.read_excel(
        workbook_path(), sheet_name=sheet_name, engine="openpyxl", dtype=object,
        keep_default_na=False, na_values=[""],
    )
