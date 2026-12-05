import argparse
import json
from pathlib import Path

from weatherlens import load_weather_data, validate_weather_data
from weatherlens import summarize_city_weather, compare_seasons


parser = argparse.ArgumentParser()
parser.add_argument("csv", help="Path to weather_2025.csv")
parser.add_argument("--output", default="results")
args = parser.parse_args()

data = load_weather_data(args.csv)
output = Path(args.output)
output.mkdir(parents=True, exist_ok=True)
summary = summarize_city_weather(data)
summary.round(3).to_csv(output / "city_summary.csv", index=False)
compare_seasons(data).round(3).to_csv(output / "seasonal_summary.csv", index=False)
(output / "validation.json").write_text(
    json.dumps(validate_weather_data(data), indent=2) + "\n"
)
print(summary.round(2).to_string(index=False))
