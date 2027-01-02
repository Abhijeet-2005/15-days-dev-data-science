"""Small artificial examples used only in tests."""

import pandas as pd
import pytest
from src.preprocessing import clean, window
from src import magnitude_analysis as a, temporal_analysis as b, earthquake_map as c


@pytest.fixture
def d():
    frame = pd.DataFrame(
        {
            "time": [
                "2023-01-01T00:00:00Z",
                "2023-01-23T00:00:00Z",
                "2023-02-01T00:00:00Z",
            ],
            "mag": ["4.6", "", "6"],
            "latitude": ["0", "-99", "30"],
            "longitude": ["0", "2", "185"],
            "depth": ["2", "8", ""],
        },
        dtype="string",
    )
    original = frame.copy()
    result = clean(frame)
    pd.testing.assert_frame_equal(frame, original)
    return result


def test_empty_selection(d):
    assert window(d, "1980-01-01", "1980-01-02").empty


def test_date(d):
    assert d.date.iloc[0].year == 2023


def test_range(d):
    assert len(a.magnitude_range(d, 4, 5)) == 1


def test_unknown(d):
    assert pd.isna(d.mag.iloc[1])


def test_coordinates(d):
    assert len(c.points(d)) == 1


def test_median(d):
    assert a.summary(d)["Median depth · km"] == 5


def test_monthly(d):
    assert b.monthly(d).Events.tolist() == [2, 1]


def test_mean(d):
    assert a.summary(d)["Mean M"] == 5.3


def test_empty(d):
    assert a.summary(d.iloc[:0])["Events"] == 0
