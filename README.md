# WeatherLens

My individual STAT 386 final project. - Kensho Okamoto

This package helps compare daily weather data. The basic functions work. The plotting functions and final report are not finished yet.

## Setup

Use Python 3.10 or newer. From this folder:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install .
python -m unittest discover -s tests -v
```

Get `data/processed/weather_2025.csv` from my [weather data repo](https://github.com/kens-04/stat386-us-weather-2025/tree/52a717590b39ebb282d97a3752a3c5b413622659). The package does not download it for you.

```python
from weatherlens import load_weather_data, filter_weather, summarize_city_weather

data = load_weather_data("weather_2025.csv")
summer = filter_weather(data, cities=["Chicago", "Miami"], season="Summer")
print(summarize_city_weather(summer))
```

To make all the summary tables:

```sh
python examples/analyze_2025.py /path/to/weather_2025.csv
```

## What works

- `load_weather_data(path)`: load the CSV and add month, season, temperature range, and wet days.
- `validate_weather_data(data)`: check missing values, repeated city-dates, bad dates, and invalid measurements.
- `filter_weather(data, cities=None, start=None, end=None, season=None)`: select cities or dates. The start and end dates are included.
- `summarize_city_weather(data)`: get a table for each city.
- `compare_seasons(data)`: get a table for each city, year, and season.

Required columns: `city`, `date`, `temp_min_c`, `temp_mean_c`, `temp_max_c`, `precipitation_mm`, `wind_max_kmh`. Dates use YYYY-MM-DD. Units must already be C, mm, and km/h.

Missing measurements stay missing. The tables show how many values were used. A wet day means at least 1 mm of rain or snow water. Missing rain does not count as a dry day. If all rain values are missing, the total also stays missing. Bad records cause an error; they are not silently removed.

Winter means Jan, Feb, and Dec in the same year. Totals only cover the available days. City summaries use all the supplied years, so filter dates first if needed. Empty filters return no rows; summaries of empty data raise an error.

## Data and work left

The example has 3,650 days across ten cities in 2025. Data: [Open-Meteo](https://open-meteo.com/) / Copernicus ERA5, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). `results/` contains tables made with this package. The weather values come from a model. One year does not show a long-term climate trend.

Next: add three plots, check missing dates more carefully, and finish the example and report. Current notes are in `report_outline.md`.

Setup reference: [Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
