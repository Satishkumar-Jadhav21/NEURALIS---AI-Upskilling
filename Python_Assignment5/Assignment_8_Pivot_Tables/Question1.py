import pandas as pd
import numpy as np

# Create sample data
dates = pd.date_range(start="2024-01-01", periods=10)

categories = np.random.choice(["A", "B", "C"], size=10)

values = np.random.randint(10, 101, size=10)

# Create DataFrame
df = pd.DataFrame({
    "Date": dates,
    "Category": categories,
    "Value": values
})

print("Original DataFrame:")
print(df)

# Create Pivot Table
pivot_table = pd.pivot_table(
    df,
    values="Value",
    index="Date",
    columns="Category",
    aggfunc="sum",
    fill_value=0
)

print("\nPivot Table:")
print(pivot_table)