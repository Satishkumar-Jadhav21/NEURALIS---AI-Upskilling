import pandas as pd

# Create the first DataFrame
df1 = pd.DataFrame({
    "A": [1, 2, 3],
    "B": [4, 5, 6]
})

# Create the second DataFrame
df2 = pd.DataFrame({
    "C": [7, 8, 9],
    "D": [10, 11, 12]
})

print("First DataFrame:")
print(df1)

print("\nSecond DataFrame:")
print(df2)

# Concatenate along rows
concat_rows = pd.concat([df1, df2], axis=0)

print("\nConcatenated Along Rows:")
print(concat_rows)

# Concatenate along columns
concat_columns = pd.concat([df1, df2], axis=1)

print("\nConcatenated Along Columns:")
print(concat_columns)