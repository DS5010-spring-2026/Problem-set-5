import pandas as pd

# Data for df1:
data1 = {
    "Id": [1, 2, 3, 4],
    "Value1": ["A", "B", "C", "D"]
}

# df1 with specified index:
df1 = pd.DataFrame(data1, index=["X", "Y", "Z", "W"])

# Data for df2:
data2 = {
    "Id": [1, 3, 5],
    "Value2": ["E", "F", "G"]
}

# df2 with specified index:
df2 = pd.DataFrame(data2, index=["X", "Z", "Q"])

# Displaying the dataframes:
print("df1:")
print(df1)

print("\ndf2:")
print(df2)
