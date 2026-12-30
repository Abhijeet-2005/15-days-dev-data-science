
"""Typed views leave original source strings available for inspection."""

import numpy as np
import pandas as pd


def number(series: pd.Series) -> pd.Series:
    """Convert values to numeric, treating invalid and infinite values as missing."""
    return (
        pd.to_numeric(series, errors="coerce")
        .astype(float)
        .replace([np.inf, -np.inf], np.nan)
    )


def clean(frame: pd.DataFrame) -> pd.DataFrame:
    """Normalize timestamps and coordinates without modifying the source frame.

    Invalid timestamps produce missing durations.
    Negative durations are marked separately.
    Zero-minute trips remain valid.
    Out-of-range coordinates are converted to missing values.
    """
    d = frame.copy().replace(["", "?", "None", "null"], pd.NA)

    d["date"] = pd.to_datetime(
        d["started_at"], format="ISO8601", errors="coerce"
    )
    end = pd.to_datetime(
        d["ended_at"], format="ISO8601", errors="coerce"
    )

    minutes = (end - d["date"]).dt.total_seconds() / 60

    d["status"] = np.select(
        [minutes.isna(), minutes.lt(0)],
        ["Invalid time", "Negative"],
        default="Valid",
    )
    d["minutes"] = minutes.where(minutes >= 0)

    d["start_lat"] = number(d["start_lat"])
    d["start_lng"] = number(d["start_lng"])

    d.loc[~d["start_lat"].between(-90, 90), "start_lat"] = np.nan
    d.loc[~d["start_lng"].between(-180, 180), "start_lng"] = np.nan

    return d


def window(
    d: pd.DataFrame,
    start: str | pd.Timestamp,
    end: str | pd.Timestamp,
) -> pd.DataFrame:
    """Filter calendar dates, including the entire final date."""
    return d.loc[
        (d["date"] >= pd.Timestamp(start))
        & (d["date"] < pd.Timestamp(end) + pd.Timedelta(days=1))
    ].copy()
