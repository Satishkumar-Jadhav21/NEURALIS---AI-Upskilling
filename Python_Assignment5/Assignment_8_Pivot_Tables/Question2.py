import pandas as pd
import numpy as np

# Create sample data
years = np.random.choice([2022, 2023, 2024], size=12)

quarters = np.random.choice(["Q1", "Q2", "Q3", "Q4"], size=12)

revenue = np.random.randint(1000, 5001, size=12)

# Create DataFrame
df = pd.DataFrame({
    "Year": years,
    "Quarter": quarters,
    "Revenue": revenue
})

print("Original DataFrame:")
print(df)

# Create Pivot Table
pivot_table = pd.pivot_table(
    df,
    values="Revenue",
    index="Year",
    columns="Quarter",
    aggfunc="mean",
    fill_value=0
)

print("\nPivot Table:")
print(pivot_table)