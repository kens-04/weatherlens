# How wet was Seattle compared with Miami in 2025?

<p class="by">Kensho Okamoto · STAT 386 · December 16, 2026</p>

## Abstract

I compared daily weather in ten U.S. cities. Seattle had the most precipitation, but Miami had the most days with at least 1 mm. At 5 mm, Seattle took the lead. One reason was the number of days with 10 to 20 mm in Seattle. The time of year also matters. Seattle had 12 wet days in summer and Miami had 60. I used the same data to compare temperature and wind.

**Keywords** — daily weather, wet days, seasonal change, Python

## Why compare these cities?

If I were planning a summer trip, I would want to know how often I might need to change my plans. A yearly total tells me how much water fell. It says little about how often it fell in June, July or August.

My first question was how temperature, precipitation and wind varied across ten cities. In my [earlier weather project](https://kens-04.github.io/data-acquisition-weather-2025.html), I saw that Seattle and Miami led on different measures. That raised a second question. Would the answer change if I counted only days with more rain, or looked at one season?

## Data and methods

I used the [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api) and its ERA5 model for all ten cities. I collected the files on November 6, 2026. One row covers one city on one local date in 2025. There are 3,650 rows and 15 columns in the [CSV](data/weather_2025.csv). I included Provo and Salt Lake City in Utah and eight other cities to compare different parts of the country. I chose the cities, so the results apply only to this set.

I first checked each U.S. city and state with the [Geocoding API](https://open-meteo.com/en/docs/geocoding-api). I used its coordinates and time zone to request the weather. I paired each saved weather file with its location by name, checked the units, and joined the ten tables by stacking their rows. I kept the daily high, low, mean, total precipitation and highest wind speed. I added the month, season, daily temperature range and a wet-day flag.

The cleaning script checks the saved files against their original checksums. It checks that every city has all 365 dates once, that the low is at most the mean and the mean is at most the high, and that precipitation and wind are never negative. All 3,650 rows passed. No values needed to be filled in or removed. The package reports gaps between dates on other files. For a missing precipitation value, it leaves that day out of the wet-day count and the number of known days.

I used pandas to group the daily rows, NumPy to check cutoffs and Matplotlib to draw the figures. WeatherLens divides the number of days at or above a cutoff by the days with known amounts. Each full-year comparison here uses 365 days. A total adds all days, even those below the cutoff. Precipitation includes the water in snow. Each daily mean temperature gets equal weight. For wind, I averaged the highest speed at 10 m on each day.

My earlier work supplied the raw files and the first city comparisons. For WeatherLens I built functions that work on other files with the same columns. I also checked four wet-day cutoffs, broke the totals into ranges, compared seasons and added an [interactive app](app.html). The [reproduction steps](https://github.com/kens-04/weatherlens#reproduce-the-results) start with the saved raw files.

## More wet days or more water?

<figure><img src="figures/precipitation.png" alt="Seattle leads annual precipitation with 1,303.3 mm. Miami leads the share of days with at least 1 mm at 43.8 percent."><figcaption>Figure 1. The two charts use the same city order. Each bar covers the full year.</figcaption></figure>

Seattle received 1,303.3 mm, about 55 mm more than Miami. Miami had 160 wet days at the 1 mm cutoff, compared with 148 in Seattle. The difference was about 3.3 percentage points. Los Angeles and Phoenix give another example. Los Angeles had three fewer wet days but more than twice as much precipitation.

### What changes when the cutoff goes up?

| Minimum per day | Miami | Seattle |
| --- | ---: | ---: |
| 1 mm | 160 | 148 |
| 5 mm | 73 | 82 |
| 10 mm | 36 | 49 |
| 20 mm | 14 | 13 |

Miami had 87 days with at least 1 mm but less than 5 mm. Seattle had 66. Removing these lighter days takes away 21 more days from Miami than from Seattle. That turns Miami's 12-day lead into a 9-day lead for Seattle.

I also put each day in just one range to see where the extra water came from.

| Daily amount | Miami total (mm) | Seattle total (mm) |
| --- | ---: | ---: |
| Under 1 mm | 29.5 | 22.6 |
| 1 to under 5 mm | 209.6 | 158.0 |
| 5 to under 10 mm | 265.8 | 237.4 |
| 10 to under 20 mm | 296.5 | 501.1 |
| 20 mm or more | 446.7 | 384.2 |

Seattle led in only one row. It had 36 days in the 10 to under 20 mm range, while Miami had 22. Those days gave Seattle a 204.6 mm lead in that range. Miami led by a combined 149.4 mm in the other four ranges. That leaves 55.2 mm for Seattle over the year. Looking only at the heaviest days would miss the reason for the gap.

### The season changes the answer too

In June through August, Miami had 60 wet days out of 92 (65.2%) and Seattle had 12 (13.0%). In the 90 winter days, Seattle had 50 and Miami had 22. Both comparisons use 1 mm. Winter here combines January, February and December of 2025. It does not describe one continuous winter.

For a summer trip in 2025, Seattle had fewer days with measurable rain by this rule. A daily total cannot tell me whether it rained all afternoon or only for a few minutes at night.

## Temperature and wind

<figure><img src="figures/temperature.png" alt="Monthly mean temperatures for Chicago, Miami, Provo and Seattle. Chicago and Provo change much more across the year than Miami."><figcaption>Figure 2. Four cities keep the lines easy to follow. Each point averages daily means for that month in 2025.</figcaption></figure>

Miami had the highest annual mean temperature (25.13°C), and Boston had the lowest (10.70°C). Chicago's mean rose from −2.94°C in winter to 23.05°C in summer. The gap was 25.99°C, compared with 6.52°C in Miami. Provo also had a large gap of 25.24°C. Even though Chicago and Provo had very cold winter days, their July averages were close to Miami's compared with January.

<figure><img src="figures/wind.png" alt="Chicago and Boston have similar mean daily maximum wind speeds above 21 km/h. Provo has the lowest at 9.95 km/h."><figcaption>Figure 3. Each bar averages 365 daily maximum wind speeds. It does not show gusts.</figcaption></figure>

Chicago led at 21.54 km/h, just ahead of Boston at 21.42 km/h. The gap of 0.12 km/h is small compared with the gap between Chicago and Provo (9.95 km/h in Provo). I would describe Chicago and Boston as close in this sample. The order alone makes the difference sound larger than it is.

## Limits and next steps

The answer to “which city was wetter?” depends on the question. Seattle received more water. Miami had more days with at least 1 mm, especially in summer. At 5 or 10 mm Seattle had more days. At 20 mm the two cities were only one day apart.

ERA5 combines a weather model with observations. A grid point can miss a local storm, and nearby mountains or the coast can affect how well it represents a city. A small change near a cutoff can move a day from one group to another. These comparisons describe one year and cannot explain why the differences occurred. Days in the same storm may also be related. I would repeat this analysis across several years and compare nearby stations before using it for a future trip. Hourly data would help answer how often rain affected daytime plans.

## Sources and contributions

[Open-Meteo](https://open-meteo.com/) supplied weather estimates from Copernicus ERA5 and city information from [GeoNames](https://www.geonames.org/). I used the free API for this class project under its [terms](https://open-meteo.com/en/terms). The [data license](https://open-meteo.com/en/licence) allows sharing with credit under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). I combined, renamed and summarized public weather data. No personal records were collected.

- [Raw files, dates and request details](https://github.com/kens-04/stat386-us-weather-2025/tree/52a717590b39ebb282d97a3752a3c5b413622659/data/raw)
- [Data dictionary](https://github.com/kens-04/weatherlens/tree/main/data) and [full results](https://github.com/kens-04/weatherlens/tree/main/results)
- [Streamlit](https://docs.streamlit.io/) and [Stlite](https://stlite.net/) for the browser app

Kensho Okamoto is the only project member. My work covers the question, data collection, package, tests, comparisons, app, report and website.

## AI assistance

I used AI to help write the Python code, run the analysis, and draft the report, app, website and slides. Checks included rebuilding the CSV from the saved files, comparing the tables with the original data, running 16 tests and trying the published app. The tutorial also ran in a fresh Python environment.
