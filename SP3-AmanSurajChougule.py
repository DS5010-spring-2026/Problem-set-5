import pandas as pd

planets = pd.read_csv("planets.csv")
print(planets.head())
# Dataset contains exoplanet discoveries; columns: method (discovery technique), number (planets found), orbital_period (days), mass (Jupiter masses), distance (light years), year (discovery year).

planets_clean = planets.dropna(inplace=False)
print(planets_clean.describe())

print(planets.groupby("method")["orbital_period"].median())

print(planets.groupby("year")["number"].mean())


""" In question you gave following two years, but I used as per the question:
Question text: since 1900
Hint: year ≥ 1980"""

planets["decade"] = (planets["year"] // 10) * 10
recent = planets[planets["year"] >= 1900]
print(recent.groupby("decade")["number"].sum())
