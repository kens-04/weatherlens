"""Rebuild the CSV from the original Open-Meteo JSON files."""
import argparse
import hashlib
import json
from pathlib import Path

import pandas as pd

from weatherlens import validate_weather_data

parser = argparse.ArgumentParser()
parser.add_argument("raw", type=Path, help="The data/raw folder of the acquisition repo")
args = parser.parse_args()
out = Path(__file__).resolve().parents[1] / "data"
out.mkdir(exist_ok=True)

places = [
    ("Provo", "Utah"), ("Salt Lake City", "Utah"), ("Seattle", "Washington"),
    ("Los Angeles", "California"), ("Phoenix", "Arizona"), ("Denver", "Colorado"),
    ("Chicago", "Illinois"), ("New York", "New York"), ("Miami", "Florida"),
    ("Boston", "Massachusetts"),
]
names = {
    "time": "date", "temperature_2m_max": "temp_max_c",
    "temperature_2m_min": "temp_min_c", "temperature_2m_mean": "temp_mean_c",
    "precipitation_sum": "precipitation_mm", "wind_speed_10m_max": "wind_max_kmh",
}
tables = []
for city, state in places:
    slug = city.lower().replace(" ", "_")
    files = {}
    for kind in ["geocoding", "weather"]:
        path = args.raw / f"{slug}_{kind}.json"
        meta = json.loads(path.with_suffix(".metadata.json").read_text())
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != meta["sha256"]:
            raise ValueError(f"File changed: {path.name}")
        files[kind] = json.loads(raw)

    matches = [p for p in files["geocoding"]["results"]
               if p.get("admin1") == state and p.get("country_code") == "US"
               and p["name"] in [city, city + " City"]]
    if len(matches) != 1:
        raise ValueError(f"Check the location for {city}")
    place = matches[0]
    weather = files["weather"]
    units = [weather["daily_units"][key] for key in names if key != "time"]
    if units != ["°C", "°C", "°C", "mm", "km/h"]:
        raise ValueError(f"Check the units for {city}")

    daily = pd.DataFrame(weather["daily"]).rename(columns=names)
    daily.insert(0, "city", city)
    daily.insert(1, "state", state)
    for col in ["latitude", "longitude", "timezone"]:
        daily[col] = place[col]
    tables.append(daily)

data = pd.concat(tables, ignore_index=True)
check = validate_weather_data(data)
if not check["valid"] or data.isna().any().any():
    raise ValueError(check)
dates = pd.to_datetime(data["date"])
expected = pd.date_range("2025-01-01", "2025-12-31")
for city, group in data.groupby("city"):
    if not pd.DatetimeIndex(dates.loc[group.index]).equals(expected):
        raise ValueError(f"Check the dates for {city}")

data["month"] = dates.dt.month
seasons = ["Winter", "Spring", "Summer", "Fall"]
data["season"] = data.month.map(lambda m: seasons[(m % 12) // 3])
data["diurnal_range_c"] = (data.temp_max_c - data.temp_min_c).round(2)
data["wet_day"] = (data.precipitation_mm >= 1).astype(int)
data.to_csv(out / "weather_2025.csv", index=False)
print(f"Saved {len(data)} rows and {len(data.columns)} columns.")
