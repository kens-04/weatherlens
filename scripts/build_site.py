"""Run the tutorial and turn the four Markdown pages into HTML."""
import subprocess
import sys
from pathlib import Path

import markdown

root = Path(__file__).resolve().parents[1]
site = root / "site"
example = site / "tutorial.py"
output = subprocess.check_output([sys.executable, example], cwd=root, text=True)
pages = {"index": "WeatherLens", "report": "Report", "tutorial": "Tutorial",
         "reference": "Functions", "app": "Streamlit app"}
for name, title in pages.items():
    if name == "app":
        continue
    source = (site / f"{name}.md").read_text()
    source = source.replace("TUTORIAL_CODE", example.read_text().strip())
    source = source.replace("TUTORIAL_RESULT", output.strip())
    body = markdown.markdown(source, extensions=["tables", "fenced_code", "toc"])
    body = body.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
    nav = ""
    for page, label in pages.items():
        current = ' aria-current="page"' if page == name else ""
        nav += f'<a href="{page}.html"{current}>{label}</a>\n'
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | 2025 U.S. weather</title>
<link rel="stylesheet" href="site/style.css">
</head>
<body>
<nav>{nav}</nav>
<main>{body}</main>
<footer>Weather data by <a href="https://open-meteo.com/">Open-Meteo</a> / Copernicus ERA5
 · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>
 · <a href="https://github.com/kens-04/weatherlens">GitHub</a></footer>
</body>
</html>
"""
    (root / f"{name}.html").write_text(html)
