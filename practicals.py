import pandas as pd
import numpy as np

# Create a Series from a list
s1 = pd.Series([5, 10, 15, 20], index=['a', 'b', 'c', 'd'])
print("Series s1:")
print(s1)
print("s1.shape:", s1.shape)
print("s1.index:", s1.index)
print("s1.dtype:", s1.dtype)
print()

# Create a DataFrame from a dictionary of lists
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Score': [85, 92, 78],
    'Passed': [True, True, False]
}
df = pd.DataFrame(data, index=['row1', 'row2', 'row3'])
print("DataFrame df:")
print(df)
print("df.shape:", df.shape)          # rows, columns
print("df.index:", df.index)          # row labels
print("df.columns:", df.columns)      # column names
print("df.dtypes:")
print(df.dtypes)
print("df.values:")
print(df.values)
print("df.size:", df.size)
