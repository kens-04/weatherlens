import weatherlens as wl

data = wl.load_weather_data("data/weather_2025.csv")
pair = wl.filter_weather(data, cities=["Miami", "Seattle"])
print(len(pair), "city-days")

for cutoff in [1, 5]:
    print(f"At least {cutoff} mm")
    table = wl.wet_days(pair, threshold=cutoff)
    print(table[["city", "valid_days", "wet_days", "percent_wet"]].round(1).to_string(index=False))

summer = wl.filter_weather(pair, season="Summer")
print("Summer, at least 1 mm")
print(wl.wet_days(summer)[["city", "valid_days", "wet_days"]].to_string(index=False))
