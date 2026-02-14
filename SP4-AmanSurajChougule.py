import pandas as pd

planets = pd.read_csv("planets.csv")

# Methods with more than 900 planets discovered:
method_totals = planets.groupby("method")["number"].sum()   
print(method_totals[method_totals > 900])                    


# Minimum and maximum orbital period for each method:
period_stats = planets.groupby("method")["orbital_period"].agg(["min", "max"])  
print(period_stats)


# Column with total planets discovered each year and displaying first 10 rows:
planets = planets.sort_values("year")                        
planets["numbers_each_years"] = planets.groupby("year")["number"].transform("sum") 
print(planets.head(10))


# Maximum orbital period for each method & identifing method with the longest period:
max_period = planets.groupby("method")["orbital_period"].max()   
print(max_period)
print("Method with longest orbital period:", max_period.idxmax())
