# Which city was wetter in 2025?

<p class="by">WeatherLens · Kensho Okamoto · STAT 386</p>

Seattle got 55.2 mm more precipitation than Miami. But Miami had 12 more wet days. Which city would you pick for a trip if you wanted to stay dry?

I used daily weather data from ten U.S. cities to see how the answer changes with the time of year and the amount of rain you care about. I also compared temperature and wind.

<a class="app" href="app.html">Try the Streamlit app</a>

## What counts as a wet day?

| Daily precipitation | Miami | Seattle |
| --- | ---: | ---: |
| At least 1 mm | 160 days | 148 days |
| At least 5 mm | 73 days | 82 days |
| At least 10 mm | 36 days | 49 days |
| At least 20 mm | 14 days | 13 days |

Both cities have 365 days of data. Each row uses a different cutoff. A day with 20 mm counts in all four rows.

[Read the report](report.html) to see where the difference comes from. You can also [follow the Python tutorial](tutorial.html) or [look up the functions](reference.html).

## Project files

- [Download the daily CSV](data/weather_2025.csv) · [Column guide and raw data](https://github.com/kens-04/weatherlens/tree/main/data)
- [GitHub repository](https://github.com/kens-04/weatherlens) · [Summary tables](https://github.com/kens-04/weatherlens/tree/main/results)
- [Paper (PDF)](paper/weatherlens.pdf) · [Presentation (PDF)](slides/weatherlens.pdf)
