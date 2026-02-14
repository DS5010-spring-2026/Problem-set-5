import pandas as pd
import matplotlib.pyplot as plt

planets = pd.read_csv("planets.csv")


# Total planets discovered each year (line plot):
yearly_totals = planets.groupby("year")["number"].sum()
print(yearly_totals)

ax = yearly_totals.plot(
    kind="line",
    figsize=(10,6),
    title="Total Number of Planets Discovered Each Year",
    grid=True,
    legend=True
)
ax.set_xlabel("Year")
ax.set_ylabel("Number of Planets")
plt.show()


# Total planets discovered by each method (bar plot):
method_totals = planets.groupby("method")["number"].sum()
print(method_totals)

ax = method_totals.plot(
    kind="bar",
    figsize=(10,6),
    title="Total Number of Planets Discovered by Each Method",
    grid=True,
    legend=True
)
ax.set_xlabel("Method")
ax.set_ylabel("Number of Planets")
plt.show()
