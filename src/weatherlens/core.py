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
    """Return errors and missing counts without changing the data."""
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

    return {
        "valid": not errors,
        "errors": errors,
        "rows": len(data),
        "duplicate_city_dates": duplicates,
        "missing_values": data[REQUIRED].isna().sum().to_dict(),
    }


def _prepare(data):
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
    """Load a CSV with temperatures in C, precipitation in mm, and wind in km/h."""
    return _prepare(pd.read_csv(Path(path)))


def filter_weather(data, cities=None, start=None, end=None, season=None):
    """Filter by city, inclusive dates, or season."""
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


def _summarize(data, groups):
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
    """Summarize the available dates for each city."""
    return _summarize(_prepare(data), ["city"])


def compare_seasons(data):
    """Summarize city/year/season; winter is Jan, Feb, and Dec of that year."""
    return _summarize(_prepare(data), ["city", "year", "season"])
