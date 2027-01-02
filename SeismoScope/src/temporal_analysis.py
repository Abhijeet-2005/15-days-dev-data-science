"""Temporal analysis for SeismoScope."""


def monthly(d):
    return d.groupby(d.date.dt.strftime("%Y-%m")).agg(
        Events=("date", "size"), Mean=("mag", "mean")
    )
