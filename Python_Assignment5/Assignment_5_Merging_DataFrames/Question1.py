import pandas as pd

# Create the first DataFrame
df1 = pd.DataFrame({
    "ID": [101, 102, 103, 104],
    "Name": ["Alice", "Bob", "Charlie", "David"]
})

# Create the second DataFrame
df2 = pd.DataFrame({
    "ID": [101, 102, 103, 104],
    "Marks": [85, 90, 78, 88]
})

print("First DataFrame:")
print(df1)

print("\nSecond DataFrame:")
print(df2)

# Merge the DataFrames using the common column 'ID'
merged_df = pd.merge(df1, df2, on="ID")

print("\nMerged DataFrame:")
print(merged_df)