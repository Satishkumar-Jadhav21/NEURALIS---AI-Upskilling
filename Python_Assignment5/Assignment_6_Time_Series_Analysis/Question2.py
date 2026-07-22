import pandas as pd
import numpy as np

# Create a date range (daily dates)
dates = pd.date_range(start="2021-01-01", periods=90, freq="D")

# Generate random values
values = np.random.randint(1, 101, size=90)

# Create the DataFrame
df = pd.DataFrame({"Value": values}, index=dates)

print("Original DataFrame:")
print(df)

# Resample by month and calculate the mean
monthly_mean = df.resample("M").mean()

print("\nMonthly Mean:")
print(monthly_mean)