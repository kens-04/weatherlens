# WeatherLens

Individual STAT 386 final project by Kensho Okamoto.

This is the midpoint version of a small Python package for comparing daily weather data. It currently loads, checks, filters, and summarizes data. Plotting functions and the final report are still in progress.

## Install and try it

Requires Python 3.10 or newer. From this repository:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install .
python -m unittest discover -s tests -v
```

```python
from weatherlens import load_weather_data, filter_weather, summarize_city_weather

data = load_weather_data("weather_2025.csv")
selected = filter_weather(data, cities=["Chicago", "Miami"], season="Summer")
print(summarize_city_weather(selected))
```

The full data and collection scripts are in my separate [data acquisition repository](https://github.com/kens-04/stat386-us-weather-2025/tree/52a717590b39ebb282d97a3752a3c5b413622659). Use its `data/processed/weather_2025.csv` file. The package does not download data automatically.

```sh
python examples/analyze_2025.py /path/to/weather_2025.csv
```

## Functions

- `load_weather_data(path)`: read a CSV and add date-related columns, temperature range, and wet-day indicator.
- `validate_weather_data(data)`: report missing values, duplicate city-dates, invalid dates, nonnumeric or infinite measurements, negative rainfall/wind, and inconsistent temperatures.
- `filter_weather(data, cities=None, start=None, end=None, season=None)`: select cities, inclusive dates, or a season.
- `summarize_city_weather(data)`: summarize the supplied period for each city.
- `compare_seasons(data)`: summarize each city, year, and season.

Required columns: `city`, `date`, `temp_min_c`, `temp_mean_c`, `temp_max_c`, `precipitation_mm`, and `wind_max_kmh`. Dates use YYYY-MM-DD. Units must already be Celsius, millimeters, and km/h. Automatic unit conversion is not implemented.

Missing measurements are preserved. Summary means skip missing values and include observation counts. Unknown precipitation is not counted as a dry day, and an entirely missing precipitation group has a missing total. Invalid records raise an error rather than being silently deleted. Empty selections are returned by filtering; summarizing an empty dataset raises an error.

Winter combines January, February, and December within the same calendar year. Totals describe available observations and are not estimates for unrecorded days. City summaries combine all supplied years unless filtered first. Plotting and checks for missing calendar dates are planned next.

## Data and next steps

The example uses 3,650 city-days from ten U.S. cities in 2025. [Open-Meteo](https://open-meteo.com/) supplied the Copernicus ERA5 weather estimates under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The files in `results/` are new summaries of that dataset. These are modeled values at selected locations, not direct station measurements or evidence of long-term climate trends.

Remaining work: three plotting functions, more tests for incomplete date coverage, a complete example analysis, and the final report/presentation. See `report_outline.md` for the current report notes.

Packaging reference: [Python Packaging User Guide](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
