from pathlib import Path

import pandas as pd


MEASUREMENTS = [
    "temp_min_c", "temp_mean_c", "temp_max_c",
    "precipitation_mm", "wind_max_kmh",
]
REQUIRED = ["city", "date"] + MEASUREMENTS
SEASONS = {
    1: "Winter", 2: "Winter", 3: "Spring", 4: "Spring",
    5: "Spring", 6: "Summer", 7: "Summer", 8: "Summer",
    9: "Fall", 10: "Fall", 11: "Fall", 12: "Winter",
}


def validate_weather_data(data):
    """Check one row per city and local day. Allow missing measurements.

    Args:
        data (pandas.DataFrame): Daily weather in C, mm and km/h.

    Returns:
        dict: Validity, errors, missing counts and gaps within each city's dates.

    Example:
        validate_weather_data(data)["valid"]
    """
    errors = []
    missing_columns = [c for c in REQUIRED if c not in data.columns]
    if missing_columns:
        return {"valid": False, "errors": [f"Missing columns: {missing_columns}"]}

    if data.empty:
        errors.append("The dataset is empty.")
    city = data["city"].astype("string").str.strip()
    dates = pd.to_datetime(data["date"], format="%Y-%m-%d", errors="coerce")
    if (city.isna() | city.eq("")).any():
        errors.append("City names cannot be missing or blank.")
    if dates.isna().any():
        errors.append("Dates must be valid YYYY-MM-DD dates.")

    keys = pd.DataFrame({"city": city, "date": dates})
    duplicates = int(keys.duplicated().sum())
    if duplicates:
        errors.append(f"Duplicate city-date records: {duplicates}")

    numeric = data[MEASUREMENTS].apply(pd.to_numeric, errors="coerce")
    for col in MEASUREMENTS:
        if (data[col].notna() & numeric[col].isna()).any():
            errors.append(f"Non-numeric values in {col}.")
        if numeric[col].isin([float("inf"), -float("inf")]).any():
            errors.append(f"Infinite values in {col}.")
    for col in ["precipitation_mm", "wind_max_kmh"]:
        if (numeric[col] < 0).any():
            errors.append(f"Negative values in {col}.")
    for low, high in [("temp_min_c", "temp_mean_c"),
                      ("temp_mean_c", "temp_max_c"),
                      ("temp_min_c", "temp_max_c")]:
        if (numeric[low] > numeric[high]).any():
            errors.append(f"{low} exceeds {high}.")

    gaps = {}
    for name, group in keys.dropna().groupby("city"):
        days = group["date"]
        gaps[name] = (days.max() - days.min()).days + 1 - days.nunique()

    return {
        "missing_dates": gaps,
        "valid": not errors,
        "errors": errors,
        "rows": len(data),
        "duplicate_city_dates": duplicates,
        "missing_values": data[REQUIRED].isna().sum().to_dict(),
    }


def _prepare(data):
    """Check and copy a daily DataFrame before deriving its weather fields."""
    result = validate_weather_data(data)
    if not result["valid"]:
        raise ValueError(" ".join(result["errors"]))
    data = data.copy()
    data["city"] = data["city"].astype("string").str.strip()
    data["date"] = pd.to_datetime(data["date"], format="%Y-%m-%d")
    data[MEASUREMENTS] = data[MEASUREMENTS].apply(pd.to_numeric)
    data["year"] = data["date"].dt.year
    data["month"] = data["date"].dt.month
    data["season"] = data["month"].map(SEASONS)
    data["diurnal_range_c"] = data["temp_max_c"] - data["temp_min_c"]
    data["wet_day"] = (data["precipitation_mm"] >= 1).astype(float)
    data.loc[data["precipitation_mm"].isna(), "wet_day"] = float("nan")
    return data.sort_values(["city", "date"]).reset_index(drop=True)


def load_weather_data(path):
    """Read a weather CSV and calculate daily fields.

    Args:
        path (str or Path): CSV path with local dates and metric units.

    Returns:
        pandas.DataFrame: Sorted days with year, month, season, range and wet day.

    Example:
        data = load_weather_data("data/weather_2025.csv")
    """
    return _prepare(pd.read_csv(Path(path)))


def filter_weather(data, cities=None, start=None, end=None, season=None):
    """Select days using any combination of filters.

    Args:
        data (pandas.DataFrame): Daily weather records.
        cities (str or list, optional): Exact city names. Default None keeps all.
        start (str or date, optional): First date, inclusive. Default None.
        end (str or date, optional): Last date, inclusive. Default None.
        season (str, optional): Winter, Spring, Summer or Fall. Default None.

    Returns:
        pandas.DataFrame: Matching rows, possibly empty.

    Example:
        filter_weather(data, cities="Seattle", season="Summer")
    """
    data = _prepare(data)
    if start is not None and end is not None and pd.Timestamp(start) > pd.Timestamp(end):
        raise ValueError("start must be before or equal to end.")
    if season is not None and season not in SEASONS.values():
        raise ValueError("season must be Winter, Spring, Summer, or Fall.")
    if cities is not None:
        if isinstance(cities, str):
            cities = [cities]
        data = data[data["city"].isin(cities)]
    if start is not None:
        data = data[data["date"] >= pd.Timestamp(start)]
    if end is not None:
        data = data[data["date"] <= pd.Timestamp(end)]
    if season is not None:
        data = data[data["season"] == season]
    return data.reset_index(drop=True)
