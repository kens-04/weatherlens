# WeatherLens report notes

Kensho Okamoto - individual project

Question: How did temperature, precipitation, and wind differ across ten U.S. cities in 2025?

Data: 3,650 daily records from Open-Meteo's ERA5 historical data. The original CSV has 15 columns. All ten cities have 365 dates, with no missing measurements or duplicate city-date records in this snapshot.

Methods: Load and validate the CSV, select cities or dates, and calculate city and seasonal summaries. Wet days have at least 1 mm of precipitation. Missing precipitation is excluded from the wet-day denominator. Winter uses January, February, and December within 2025.

Initial results:
- Miami's mean temperature was 25.13 C, compared with 10.70 C in Boston.
- Seattle had 1,303.3 mm of precipitation over 148 wet days. Miami had 1,248.1 mm over 160 wet days.
- Chicago's summer-minus-winter mean temperature difference was 25.99 C; Miami's was 6.52 C.

Limitations: Selected cities and one year only; modeled grid estimates rather than direct station measurements. Missing dates in other datasets still need more checks. Totals only describe the observed period.

To finish: Add three reusable plots, explain the wind results, expand the example analysis, and write the final discussion and presentation. This is an outline, not the final report.
