"""Magnitude analysis for SeismoScope."""


def magnitude_range(d, low, high):
    return d.loc[d.mag.between(low, high)]


def summary(d):
    return {
        "Events": len(d),
        "Maximum M": d.mag.max(),
        "Mean M": d.mag.mean(),
        "Median depth · km": d.depth.median(),
    }
