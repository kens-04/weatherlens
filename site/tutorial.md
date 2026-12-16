# Count wet days in two cities

Would you get the same answer if you counted only days with at least 5 mm? You can check this in a few lines of Python.

## 1. Set up the project

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and Git first. Run these commands in a terminal. The repository includes the daily CSV.

~~~sh
git clone https://github.com/kens-04/weatherlens.git
cd weatherlens
uv sync --locked --python 3.12
~~~

## 2. Run the comparison

Use the following code in a Python file in the project folder. It is also saved as [site/tutorial.py](https://github.com/kens-04/weatherlens/blob/main/site/tutorial.py). Run the saved copy with `uv run --locked python site/tutorial.py`.

The first filter keeps the two cities. The loop changes only the cutoff. The last filter keeps June, July and August.

~~~python
TUTORIAL_CODE
~~~

## 3. Read the output

The site build runs the code above. It produces this output.

~~~text
TUTORIAL_RESULT
~~~

Miami leads by 12 days at 1 mm. Seattle leads by 9 days at 5 mm. The number of valid days stays at 365, so a change in missing data cannot explain the switch.

The summer result answers a different question. During the same 92 days, Miami had 60 wet days and Seattle had 12. In the [app](app.html), pick Summer and 1 mm to check it. Try Winter next and compare the counts.

## 4. Make a graph

Run the following after the example in the same file. The chart will appear in your working folder.

~~~python
fig = wl.plot_precipitation(pair, threshold=5)
fig.savefig("two_cities.png")
~~~

The left panel shows the total for all days. The right panel shows the share that reached 5 mm. See the [function guide](reference.html) for other options.
