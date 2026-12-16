"""Make the tables and figures for the 2025 report."""
import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

import weatherlens as wl

parser = argparse.ArgumentParser()
parser.add_argument("csv", nargs="?", default="data/weather_2025.csv")
parser.add_argument("--output", default="results")
args = parser.parse_args()

out = Path(args.output)
out.mkdir(exist_ok=True, parents=True)
figures = Path("figures")
figures.mkdir(exist_ok=True)

data = wl.load_weather_data(args.csv)
checks = wl.validate_weather_data(data)
(out / "validation.json").write_text(json.dumps(checks, indent=2) + "\n")
city = wl.summarize_city_weather(data)
season = wl.compare_seasons(data)
city.round(3).to_csv(out / "city_summary.csv", index=False)
season.round(3).to_csv(out / "seasonal_summary.csv", index=False)

tables = []
for cutoff in [1, 5, 10, 20]:
    counts = wl.wet_days(data, cutoff)
    counts["threshold_mm"] = cutoff
    tables.append(counts)
pd.concat(tables).round(3).to_csv(out / "wet_days.csv", index=False)

pair = wl.filter_weather(data, cities=["Seattle", "Miami"])
bins = [0, 1, 5, 10, 20, float("inf")]
labels = ["under 1", "1 to <5", "5 to <10", "10 to <20", "20 or more"]
band = pd.cut(pair.precipitation_mm, bins, right=False, labels=labels)
amounts = pair.groupby(["city", band.rename("band_mm")], observed=True)
by_band = amounts.precipitation_mm.agg(days="count", total_mm="sum")
by_band.round(1).to_csv(out / "rain_bands.csv")

cities = wl.filter_weather(data, cities=["Chicago", "Miami", "Provo", "Seattle"])
charts = {
    "temperature": wl.plot_temperature_trends(cities),
    "precipitation": wl.plot_precipitation(data),
    "wind": wl.plot_wind(data),
}
for name, fig in charts.items():
    fig.savefig(figures / f"{name}.png", dpi=145)
    plt.close(fig)
print(by_band)
