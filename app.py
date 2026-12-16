from pathlib import Path
import streamlit as st
import weatherlens as wl

st.set_page_config(page_title="WeatherLens", layout="centered")
st.title("Which city had more wet days?")
st.write("Try Seattle and Miami. Change the cutoff from 1 to 5 mm and see who leads.")

path = Path(__file__).parent / "data" / "weather_2025.csv"
data = wl.load_weather_data(path)
cities = st.multiselect("Cities", sorted(data.city.unique()), ["Seattle", "Miami"])
season = st.selectbox("Time in 2025", ["Full year", "Winter", "Spring", "Summer", "Fall"])
cutoff = st.radio("Minimum precipitation for a wet day (mm)", [1, 5, 10, 20], horizontal=True)

if not cities:
    st.info("Pick at least one city to see a comparison.")
    st.stop()

part = wl.filter_weather(data, cities=cities, season=None if season == "Full year" else season)
if part.empty:
    st.info("No days match. Try another city or season.")
    st.stop()

rain = wl.wet_days(part, cutoff).sort_values("wet_days", ascending=False)
rain = rain.set_index("city")
leaders = rain.index[rain.wet_days == rain.wet_days.max()]
st.subheader(f"{', '.join(leaders)} · {int(rain.wet_days.max())} wet days")
st.write(f"{season}, 2025. The bars show the share of days with at least {cutoff} mm.")
st.bar_chart(rain[["percent_wet"]].rename(columns={"percent_wet": "Wet days (%)"}),
             x_label="City", y_label="Wet days (%)", color="#326891", height=265)
st.table(rain.rename(columns={"valid_days": "Days", "wet_days": "Wet days",
                             "percent_wet": "Wet (%)", "total_mm": "Total (mm)"}).round(1))
st.caption("The total includes all days. Changing the cutoff only changes the count and percent.")
if season == "Winter":
    st.caption("Winter combines January, February and December 2025.")
st.subheader("Temperature and wind for the same days")
city = wl.summarize_city_weather(part).set_index("city")
st.table(city[["mean_temp_c", "mean_daily_max_wind_kmh"]].rename(columns={
    "mean_temp_c": "Mean temperature (°C)",
    "mean_daily_max_wind_kmh": "Mean daily max wind (km/h)",
}).round(2))
st.caption("Wind is the average of each day's highest wind speed at 10 m.")
st.caption("2025 estimates from [Open-Meteo](https://open-meteo.com/) / ERA5. "
           "Summaries under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).")
st.markdown("[Read the report](https://kens-04.github.io/weatherlens/report.html) · "
            "[See the code](https://github.com/kens-04/weatherlens)")
