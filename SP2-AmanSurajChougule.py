import pandas as pd

# Creating df1:
data1 = {"ID1": [1, 2, 3],
         "ID2": [101, 102, 103],
         "Value1": ["A", "B", "C"]}
df1 = pd.DataFrame(data1)

# Creating df2:
data2 = {"ID1": [2, 3, 4],
         "ID2": [102, 103, 104],
         "Value2": ["X", "Y", "Z"]}
df2 = pd.DataFrame(data2)

# Creating df3:
data3 = {"ID3": [101, 102, 103],
         "Value3": ["Apple", "Banana", "Cherry"]}
df3 = pd.DataFrame(data3)

print("df1:")
print(df1)
print("\ndf2:")
print(df2)
print("\ndf3:")
print(df3)

# Concatenating:
df_concat = pd.concat([df1, df2, df3])

print("\nConcatenated DataFrame:")
print(df_concat)

# Merging:
merge1 = pd.merge(df1, df2, on=["ID1", "ID2"])

final_merge = pd.merge(merge1, df3,
                       left_on="ID2",
                       right_on="ID3")

print("\nFinal Merged DataFrame:")
print(final_merge)
