import pandas as pd

# Create a DataFrame
df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "David", "Emma"]
})

print("Original DataFrame:")
print(df)

# Convert names to uppercase
df["Name"] = df["Name"].str.upper()

print("\nDataFrame after converting to uppercase:")
print(df)