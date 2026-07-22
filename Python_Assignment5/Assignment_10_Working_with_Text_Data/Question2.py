import pandas as pd

# Create a DataFrame
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "David", "Emma"]
})

print("Original DataFrame:")
print(df)

# Extract the first three characters
df["First_3_Characters"] = df["Name"].str[:3]

print("\nDataFrame after extracting first three characters:")
print(df)