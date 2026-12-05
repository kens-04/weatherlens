import unittest
from io import StringIO

import pandas as pd

from weatherlens import (
    validate_weather_data, filter_weather,
    summarize_city_weather, compare_seasons,
)


class WeatherTests(unittest.TestCase):
    def setUp(self):
        self.data = pd.read_csv(StringIO(
            "city,date,temp_min_c,temp_mean_c,temp_max_c,precipitation_mm,wind_max_kmh\n"
            "A,2025-01-01,0,5,10,0,10\n"
            "A,2025-01-02,2,7,12,2,20\n"
            "A,2025-07-01,10,15,20,,30\n"
            "B,2025-01-01,-5,0,5,1,5\n"
        ))

    def test_city_summary_and_missing_rain(self):
        row = summarize_city_weather(self.data).set_index("city").loc["A"]
        self.assertEqual(row["days"], 3)
        self.assertEqual(row["precipitation_days"], 2)
        self.assertEqual(row["precipitation_mm"], 2)
        self.assertEqual(row["wet_day_fraction"], 0.5)
        self.assertEqual(row["mean_daily_max_wind_kmh"], 20)
        self.assertEqual(row["mean_temp_c"], 9)

    def test_all_missing_rain_stays_missing(self):
        self.data["precipitation_mm"] = float("nan")
        result = summarize_city_weather(self.data)
        self.assertTrue(result[["precipitation_mm", "wet_days", "wet_day_fraction"]].isna().all().all())

    def test_filter_dates_and_city(self):
        result = filter_weather(self.data, cities="A", start="2025-01-02", end="2025-01-02")
        self.assertEqual(len(result), 1)
        self.assertEqual(result.iloc[0]["temp_mean_c"], 7)

    def test_filter_season_and_no_matches(self):
        self.assertEqual(len(filter_weather(self.data, season="Summer")), 1)
        self.assertTrue(filter_weather(self.data, cities="Unknown").empty)
        with self.assertRaises(ValueError):
            filter_weather(self.data, season="summer")

    def test_invalid_date_and_reversed_range(self):
        self.data.loc[0, "date"] = "2025-02-30"
        self.assertFalse(validate_weather_data(self.data)["valid"])
        self.setUp()
        with self.assertRaises(ValueError):
            filter_weather(self.data, start="2025-02-01", end="2025-01-01")

    def test_duplicates(self):
        repeated = pd.concat([self.data, self.data.iloc[[0]]])
        self.assertFalse(validate_weather_data(repeated)["valid"])
        with self.assertRaises(ValueError):
            summarize_city_weather(repeated)

    def test_invalid_measurements(self):
        for col, value in [("precipitation_mm", -1), ("wind_max_kmh", float("inf")),
                           ("temp_min_c", 11), ("temp_mean_c", "bad")]:
            data = self.data.copy().astype({col: object})
            data.loc[0, col] = value
            self.assertFalse(validate_weather_data(data)["valid"])

    def test_missing_columns_and_city(self):
        self.assertFalse(validate_weather_data(self.data.drop(columns="date"))["valid"])
        self.data.loc[0, "city"] = "  "
        self.assertFalse(validate_weather_data(self.data)["valid"])

    def test_seasons_keep_years_separate(self):
        extra = self.data.iloc[[0]].copy()
        extra["date"] = "2026-01-01"
        result = compare_seasons(pd.concat([self.data, extra]))
        self.assertEqual(len(result[result["city"] == "A"]), 3)
        winter = result[(result["city"] == "A") & (result["year"] == 2025) & (result["season"] == "Winter")]
        self.assertEqual(winter.iloc[0]["mean_temp_c"], 6)

    def test_input_is_not_modified(self):
        original = self.data.copy(deep=True)
        summarize_city_weather(self.data)
        filter_weather(self.data, cities="A")
        pd.testing.assert_frame_equal(self.data, original)


if __name__ == "__main__":
    unittest.main()
