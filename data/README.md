# The weather data

Each row in [weather_2025.csv](weather_2025.csv) covers one city on one local day. There are 365 days for each of ten U.S. cities. The data cover January 1 to December 31, 2025.

I collected the data on November 6, 2026 (UTC) for my [data acquisition project](https://github.com/kens-04/stat386-us-weather-2025/tree/52a717590b39ebb282d97a3752a3c5b413622659). The [original JSON and request details](https://github.com/kens-04/stat386-us-weather-2025/tree/52a717590b39ebb282d97a3752a3c5b413622659/data/raw) and [collection code](https://github.com/kens-04/stat386-us-weather-2025/blob/52a717590b39ebb282d97a3752a3c5b413622659/scripts/collect.py) are saved with that project. Each weather file is paired with its city lookup by file name. See the [location table](https://github.com/kens-04/stat386-us-weather-2025/blob/52a717590b39ebb282d97a3752a3c5b413622659/data/processed/cities.csv) for the requested and returned grid points.

| Column | What it means |
| --- | --- |
| city | City name. Use a unique city label for each location. |
| state | U.S. state used to check the city name |
| date | Local calendar day, YYYY-MM-DD |
| temp_max_c | Highest air temperature at 2 m in °C |
| temp_min_c | Lowest air temperature at 2 m in °C |
| temp_mean_c | Mean air temperature at 2 m in °C |
| precipitation_mm | Daily rain and water from snow in mm |
| wind_max_kmh | Highest wind speed of the day at 10 m in km/h. Gusts are a separate measure. |
| latitude | Requested latitude in degrees north |
| longitude | Requested longitude in degrees east |
| timezone | Local time zone from the city lookup |
| month | Month number, 1 through 12 |
| season | Winter (Dec–Feb), spring (Mar–May), summer (Jun–Aug), fall (Sep–Nov) |
| diurnal_range_c | Daily high minus daily low in °C |
| wet_day | 1 if precipitation was at least 1 mm, otherwise 0 |

WeatherLens also adds year when loading a file. It rebuilds the four derived columns from the dates and measurements. Winter groups Jan, Feb and Dec in the same calendar year. The app can use different cutoffs without changing the file.

Weather data by [Open-Meteo](https://open-meteo.com/) using Copernicus ERA5. City data by [GeoNames](https://www.geonames.org/) through Open-Meteo. The CSV combines these sources. I renamed columns, added four fields and made summary tables and figures. The data and derived results are shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [source and license notes](https://github.com/kens-04/stat386-us-weather-2025/blob/52a717590b39ebb282d97a3752a3c5b413622659/DATA_LICENSE.md).
