# WeatherLens functions

Start with `import weatherlens as wl`. All examples use the daily CSV in the [tutorial](tutorial.html). Functions that take `data` expect a pandas DataFrame. They leave the input unchanged.

## Load and check data

A CSV needs these seven columns. Use one row for each city and local date. City names must identify separate places.

| Column | Input |
| --- | --- |
| city | City name |
| date | YYYY-MM-DD |
| temp_min_c, temp_mean_c, temp_max_c | Daily low, mean and high in °C |
| precipitation_mm | Daily total in mm |
| wind_max_kmh | Daily maximum wind speed at 10 m in km/h |

### load_weather_data(path)

`path` is a string or a Path pointing to a CSV. Returns a pandas DataFrame sorted by city and date. It adds or updates year, month, season, high minus low, and a 1 mm wet-day flag. Supply metric units. There is no unit conversion.

~~~python
import weatherlens as wl
data = wl.load_weather_data("data/weather_2025.csv")
~~~

### validate_weather_data(data)

Returns a dict. Check `valid` and `errors` first. With all required columns present, it also shows the row count, duplicates, missing values and skipped dates between each city's first and last day. A gap is a warning. It cannot detect days missing from the start or end of a period.

~~~python
check = wl.validate_weather_data(data)
print(check["missing_dates"])
~~~

Missing measurements are allowed. Blank city names, bad dates, duplicate keys, invalid numbers, negative wind or precipitation and inconsistent temperatures cause errors. The other functions raise ValueError for invalid or empty input.

### filter_weather(data, cities=None, start=None, end=None, season=None)

Returns a pandas DataFrame. Choose a city name or a list of names in `cities`. Give `start` and `end` as date objects or YYYY-MM-DD strings. Both endpoints count. Use Winter, Spring, Summer or Fall for `season` (str). Each option defaults to None, so that filter is off. A valid search can return zero rows.

~~~python
pair = wl.filter_weather(data, cities=["Miami", "Seattle"])
june = wl.filter_weather(pair, start="2025-06-01", end="2025-06-30")
~~~

## Compare cities and seasons

### summarize_city_weather(data)

Returns a pandas DataFrame with one row per city for all supplied dates. It reports the number of days, valid counts, mean temperature, total precipitation, wet days and their fraction at 1 mm, mean daily high wind speed, and mean temperature range. Means use only known values. A total stays missing if all values are missing.

~~~python
print(wl.summarize_city_weather(june))
~~~

### compare_seasons(data)

Returns the same measures in a pandas DataFrame grouped by city, year and season. Winter combines January, February and December of that calendar year. Spring starts in March, summer in June and fall in September. A partial season includes only the rows you pass in.

~~~python
print(wl.compare_seasons(pair)[["city", "season", "mean_temp_c"]])
~~~

### wet_days(data, threshold=1)

`threshold` is a positive number in mm, with a default of 1. Returns a pandas DataFrame with city, valid days, days at or above the cutoff, percent wet (0–100), and total mm for all known days. A missing amount stays out of the denominator. The original wet-day flag stays at 1 mm.

~~~python
print(wl.wet_days(pair, threshold=5))
~~~

## Make a plot

All three functions take daily records as a pandas DataFrame and return a Matplotlib Figure. Save it with `savefig` or display it in a notebook.

### plot_temperature_trends(data)

Plots one line per city. Each point is the mean of the daily mean temperatures available in a calendar month. Filter large lists of cities first.

~~~python
wl.plot_temperature_trends(pair).savefig("months.png")
~~~

### plot_precipitation(data, threshold=1)

Plots the full total next to the percent of wet days. The optional positive number `threshold` sets the cutoff in mm. It defaults to 1. Compare periods with the same coverage before using totals.

~~~python
wl.plot_precipitation(pair, threshold=5).savefig("rain.png")
~~~

### plot_wind(data)

Plots each city's mean of daily maximum wind speeds in km/h. This measure does not describe gusts or the average over all hours.

~~~python
wl.plot_wind(data).savefig("wind.png")
~~~
