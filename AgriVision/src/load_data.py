"""Read raw records for AgriVision without modifying the source files."""

from pathlib import Path

import pandas as pd


def get_dataset_path(filename="crop_production.csv"):
    """Resolve a raw filename relative to this module."""
    return Path(__file__).resolve().parents[1] / "data" / "raw" / filename


def load_dataset(filename="crop_production.csv"):
    """Return the original columns and rows with pandas type inference."""
    path = get_dataset_path(filename)
    if not path.is_file():
        raise FileNotFoundError(f"Missing dataset at {path}")
    try:
        frame = pd.read_csv(path, encoding="utf-8")
    except pd.errors.EmptyDataError as error:
        raise ValueError(f"No CSV header in {path.name}") from error
    except (pd.errors.ParserError, UnicodeDecodeError) as error:
        raise ValueError(f"Check CSV formatting in {path.name}") from error
    if frame.empty:
        raise ValueError(f"No observations in {path.name}")
    return frame


def display_dataset_info(frame):
    """Print a preview and basic checks without changing the frame."""
    print(frame.head(10).to_string(index=False))
    print("Dimensions", frame.shape)
    frame.info()
    print(frame.describe().T)
    print("Missing values per column")
    print(frame.isna().sum())


def load_crop_data():
    """Read crop observations separately from climate."""
    return load_dataset("crop_production.csv")


def load_climate_data():
    """Read the seasonal weather records."""
    return load_dataset("climate_data.csv")


if __name__ == "__main__":
    display_dataset_info(load_crop_data())
    display_dataset_info(load_climate_data())
