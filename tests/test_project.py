from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pytest

import weatherlens as wl


@pytest.fixture
def daily():
    """Load the full CSV for the package checks."""
    return wl.load_weather_data(Path(__file__).parents[1] / "data/weather_2025.csv")


def test_snapshot(daily):
    assert daily.city.nunique() == 10
    assert daily.groupby("city").date.nunique().eq(365).all()
    assert len(wl.compare_seasons(daily)) == 40


def test_threshold_and_denominator(daily):
    small = daily.iloc[:4].copy()
    small["precipitation_mm"] = [0, 1, 5, None]
    row = wl.wet_days(small, 5).iloc[0]
    assert row.valid_days == 3 and row.wet_days == 1
    assert row.total_mm == 6 and row.percent_wet == pytest.approx(100/3)
    with pytest.raises(ValueError):
        wl.wet_days(small, 0)


def test_date_gap(daily):
    sample = daily.iloc[[0, 1, 3]]
    assert wl.validate_weather_data(sample)["missing_dates"] == {"Boston": 1}


def test_seattle_and_miami(daily):
    pair = wl.filter_weather(daily, cities=["Seattle", "Miami"])
    assert wl.wet_days(pair).set_index("city").wet_days.to_dict() == {"Miami": 160, "Seattle": 148}
    assert wl.wet_days(pair, 5).set_index("city").wet_days.to_dict() == {"Miami": 73, "Seattle": 82}


def test_plots(daily):
    pair = wl.filter_weather(daily, cities=["Seattle", "Miami"])
    temp = wl.plot_temperature_trends(pair)
    assert len(temp.axes[0].lines) == 2
    assert len(temp.axes[0].lines[0].get_ydata()) == 12
    rain = wl.plot_precipitation(pair, 5)
    assert len(rain.axes) == 2
    assert max(p.get_width() for p in rain.axes[0].patches) == pytest.approx(1303.3)
    wind = wl.plot_wind(pair)
    assert len(wind.axes[0].patches) == 2
    plt.close("all")


def test_app():
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file(Path(__file__).resolve().parents[1] / "app.py", default_timeout=30).run()
    assert not app.exception and "Miami" in app.subheader[0].value
    app.radio[0].set_value(5).run()
    assert "Seattle" in app.subheader[0].value
    app.selectbox[0].set_value("Summer").run()
    assert "Miami" in app.subheader[0].value
    app.multiselect[0].set_value([]).run()
    assert not app.exception and "Pick" in app.info[0].value
