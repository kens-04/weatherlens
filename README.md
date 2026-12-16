# WeatherLens

Kensho Okamoto · STAT 386 · Individual final project

[Project website](https://kens-04.github.io/weatherlens/) · [Report](https://kens-04.github.io/weatherlens/report.html) · [Package docs](https://kens-04.github.io/weatherlens/reference.html) · [Tutorial](https://kens-04.github.io/weatherlens/tutorial.html) · [Streamlit app](https://kens-04.github.io/weatherlens/app.html)

Which city was wetter in 2025? Seattle had 55.2 mm more precipitation than Miami. Miami had 12 more days at 1 mm or above. Change the cutoff to 5 mm and Seattle had 9 more days. The package also compares temperature and wind for ten U.S. cities.

## Install

With Git and [uv](https://docs.astral.sh/uv/getting-started/installation/) installed, run the following commands.

~~~sh
git clone https://github.com/kens-04/weatherlens.git
cd weatherlens
uv sync --locked --python 3.12
uv run --locked python site/tutorial.py
uv run --locked pytest -q
uv run --locked streamlit run app.py
~~~

Stop the app with Ctrl+C. The shared version runs the same Python app on GitHub Pages with [Stlite](https://stlite.net/). The first visit downloads Python into your browser.

To install just the package in your own Python environment, use Python 3.11 or newer and run `python -m pip install git+https://github.com/kens-04/weatherlens.git`. Download the [CSV](https://kens-04.github.io/weatherlens/data/weather_2025.csv) separately if you have not cloned the project.

~~~python
import weatherlens as wl

data = wl.load_weather_data("data/weather_2025.csv")
pair = wl.filter_weather(data, cities=["Seattle", "Miami"])
print(wl.wet_days(pair, threshold=5))
~~~

## Reproduce the results

The ready-to-use [daily data](data/weather_2025.csv) have 3,650 rows and 15 columns. See the [data dictionary](data/README.md) for units and assumptions. To start with the original JSON, run these commands from the WeatherLens folder. The checkout fixes the input to the files used here.

~~~sh
git clone https://github.com/kens-04/stat386-us-weather-2025.git ../weather-source
git -C ../weather-source checkout 52a717590b39ebb282d97a3752a3c5b413622659
uv run --locked python scripts/clean_data.py ../weather-source/data/raw
~~~

Run these with either the included or rebuilt CSV.

~~~sh
uv run --locked python examples/analyze_2025.py
uv run --locked python scripts/build_site.py
~~~

The first command saves tables to [results](results) and charts to [figures](figures). The second runs the tutorial and builds the HTML pages from [site](site). No login, API key or environment variables are needed. To rebuild the extra PDFs with Tectonic, run `tectonic paper/weatherlens.tex` and `tectonic slides/weatherlens.tex` from this folder after making the plots.

## Files

- [src/weatherlens](src/weatherlens) has the cleaning, analysis and plotting functions.
- [app.py](app.py) lets you choose cities, a season and a wet-day cutoff. [app.html](app.html) runs it in the browser.
- [tests](tests) covers missing data, dates, city comparisons, plots and app controls.
- [Paper](paper/weatherlens.pdf) and [slides](slides/weatherlens.pdf) include their LaTeX sources in the same folders.
- The install settings are in pyproject.toml. The setup.py entry point reads them. uv.lock includes the app, tests and site tools. The pip alternative is `python -m pip install -r requirements.txt`.

## Sources

I collected the [raw weather and location files](https://github.com/kens-04/stat386-us-weather-2025/tree/52a717590b39ebb282d97a3752a3c5b413622659/data/raw) on November 6, 2026 for my [earlier project](https://kens-04.github.io/data-acquisition-weather-2025.html). Here is the [collection script](https://github.com/kens-04/stat386-us-weather-2025/blob/52a717590b39ebb282d97a3752a3c5b413622659/scripts/collect.py). I added reusable functions, tests, a cutoff and season comparison, new plots, the app and the website for this project.

Weather data by [Open-Meteo](https://open-meteo.com/en/docs/historical-weather-api) using Copernicus ERA5. Locations by [GeoNames](https://www.geonames.org/). I combined the files, added fields, summarized days and drew the charts under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The data are model estimates for selected locations in one year.
