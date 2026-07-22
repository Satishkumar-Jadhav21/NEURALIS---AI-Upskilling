import pandas as pd
import numpy as np

# Create random product names
products = np.random.choice(
    ["Laptop", "Mobile", "Tablet", "Monitor", "Keyboard"],
    size=10
)

# Create random categories
categories = np.random.choice(
    ["Electronics", "Accessories"],
    size=10
)

# Create random sales values
sales = np.random.randint(100, 1001, size=10)

# Create the DataFrame
df = pd.DataFrame({
    "Product": products,
    "Category": categories,
    "Sales": sales
})

print("Original DataFrame:")
print(df)

# Group by Category and calculate total sales
total_sales = df.groupby("Category")["Sales"].sum()

print("\nTotal Sales by Category:")
print(total_sales)