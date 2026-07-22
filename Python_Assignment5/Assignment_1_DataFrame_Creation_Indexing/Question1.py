import pandas as pd
import numpy as np

# Create a DataFrame with 6 rows and 4 columns
data = np.random.randint(1, 101, size=(6, 4))

# Create the DataFrame
df = pd.DataFrame(data, columns=["ID", "A", "B", "C"])

print("Original DataFrame:")
print(df)

# Set the first column (ID) as the index
df.set_index("ID", inplace=True)

print("\nDataFrame after setting 'ID' as the index:")
print(df)