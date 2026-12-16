import numpy as np

from .core import _prepare


def _summarize(data, groups):
    """Group daily records and return a DataFrame with counts, sums and means."""
    result = data.groupby(groups).agg(
        days=("date", "size"),
        temperature_days=("temp_mean_c", "count"),
        precipitation_days=("precipitation_mm", "count"),
        wind_days=("wind_max_kmh", "count"),
        mean_temp_c=("temp_mean_c", "mean"),
        precipitation_mm=("precipitation_mm", lambda x: x.sum(min_count=1)),
        wet_days=("wet_day", lambda x: x.sum(min_count=1)),
        wet_day_fraction=("wet_day", "mean"),
        mean_daily_max_wind_kmh=("wind_max_kmh", "mean"),
        mean_diurnal_range_c=("diurnal_range_c", "mean"),
    )
    return result.reset_index()


def summarize_city_weather(data):
    """Summarize all supplied days for each city.

    Args:
        data (pandas.DataFrame): Daily records for the chosen period.

    Returns:
        pandas.DataFrame: One row per city with valid counts, means and totals.

    Example:
        summarize_city_weather(data)
    """
    return _summarize(_prepare(data), ["city"])


def compare_seasons(data):
    """Compare seasons within each calendar year.

    Args:
        data (pandas.DataFrame): Daily records. Winter uses Jan, Feb and Dec.

    Returns:
        pandas.DataFrame: One summary per observed city, year and season.

    Example:
        compare_seasons(data)
    """
    return _summarize(_prepare(data), ["city", "year", "season"])


def wet_days(data, threshold=1):
    """Count days with at least the chosen amount of precipitation.

    Args:
        data (pandas.DataFrame): Daily records. Missing amounts are excluded.
        threshold (float): Minimum amount in mm. Default 1. Must be positive.

    Returns:
        pandas.DataFrame: Valid days, wet days, percent wet and total mm by city.

    Example:
        wet_days(data, threshold=5)
    """
    if not np.isfinite(threshold) or threshold <= 0:
        raise ValueError("Choose a positive number of millimeters.")
    daily = _prepare(data)
    rain = daily["precipitation_mm"]
    daily["wet"] = (rain >= threshold).where(rain.notna()).astype(float)
    table = daily.groupby("city").agg(
        valid_days=("wet", "count"),
        wet_days=("wet", lambda x: x.sum(min_count=1)),
        percent_wet=("wet", "mean"),
        total_mm=("precipitation_mm", lambda x: x.sum(min_count=1)),
    )
    table["percent_wet"] *= 100
    return table.reset_index()
