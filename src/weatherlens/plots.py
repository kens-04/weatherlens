from .core import _prepare
from .analysis import summarize_city_weather, wet_days


def plot_temperature_trends(data):
    """Plot monthly means of daily mean temperature.

    Args:
        data (pandas.DataFrame): Daily records in degrees C.

    Returns:
        matplotlib.figure.Figure: One line per city, with gaps for missing months.

    Example:
        plot_temperature_trends(data).savefig("temperature.png")
    """
    import matplotlib.pyplot as plt
    import matplotlib.dates as dates

    daily = _prepare(data)
    month = daily["date"].dt.to_period("M")
    means = daily.groupby([month, "city"])["temp_mean_c"].mean().unstack()
    months = means.index
    means.index = months.to_timestamp()
    means = means.asfreq("MS")
    fig, ax = plt.subplots(figsize=(8, 4.3), layout="constrained")
    for city in means:
        ax.plot(means.index, means[city], marker="o", markersize=4, label=city)
    ax.xaxis.set_major_locator(dates.MonthLocator(interval=max(1, len(means) // 10)))
    ax.xaxis.set_major_formatter(dates.DateFormatter("%b" if months[0].year == months[-1].year else "%b %y"))
    ax.set_ylabel("Mean temperature (°C)")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(ncol=2, frameon=False)
    return fig


def plot_precipitation(data, threshold=1):
    """Compare total precipitation and the share of wet days.

    Args:
        data (pandas.DataFrame): Daily records with precipitation in mm.
        threshold (float): Minimum mm for a wet day. Default 1.

    Returns:
        matplotlib.figure.Figure: Two bar charts in the same city order.

    Example:
        plot_precipitation(data, 5).savefig("precipitation.png")
    """
    import matplotlib.pyplot as plt

    table = wet_days(data, threshold).sort_values("total_mm")
    fig, axes = plt.subplots(1, 2, figsize=(9, 4.6), sharey=True, layout="constrained")
    axes[0].barh(table.city, table.total_mm, color="#34688d")
    axes[1].barh(table.city, table.percent_wet, color="#b25e36")
    axes[0].set_xlabel("Total precipitation (mm)")
    axes[1].set_xlabel(f"Days with at least {threshold:g} mm (%)")
    for ax in axes:
        ax.bar_label(ax.containers[0], fmt="%.1f", padding=3, fontsize=9)
        ax.margins(x=0.24)
    return fig


def plot_wind(data):
    """Plot the mean daily maximum wind speed for each city.

    Args:
        data (pandas.DataFrame): Daily records with 10 m wind speed in km/h.

    Returns:
        matplotlib.figure.Figure: Horizontal bar chart ordered by wind speed.

    Example:
        plot_wind(data).savefig("wind.png")
    """
    import matplotlib.pyplot as plt

    col = "mean_daily_max_wind_kmh"
    table = summarize_city_weather(data).sort_values(col)
    fig, ax = plt.subplots(figsize=(7.5, 4.2), layout="constrained")
    bars = ax.barh(table.city, table[col], color="#34688d")
    ax.bar_label(bars, fmt="%.2f", padding=4)
    ax.margins(x=0.15)
    ax.set_xlabel("Mean daily maximum wind speed (km/h)")
    return fig
