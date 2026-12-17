import pandas as pd
import os

# Check the most recent CSV file
csv_files = [f for f in os.listdir("outputs/single-intersection") if f.endswith('.csv')]
latest_csv = sorted(csv_files)[-1]
csv_path = f"outputs/single-intersection/{latest_csv}"

print(f"Reading CSV: {csv_path}")
df = pd.read_csv(csv_path)
print(f"Columns: {list(df.columns)}")
print(f"Shape: {df.shape}")
print(f"Data types: {df.dtypes}")
print("\nFirst 5 rows:")
print(df.head())
print("\nLast 5 rows:")
print(df.tail())

# Check if there are any other columns that might be hidden
print(f"\nAll column names: {list(df.columns)}")
print(f"Number of columns: {len(df.columns)}")

# Try to read with different parameters
try:
    df2 = pd.read_csv(csv_path, sep=',', header=0)
    print(f"\nWith explicit parameters - Columns: {list(df2.columns)}")
except Exception as e:
    print(f"Error reading with explicit parameters: {e}")

# Check if the file might have multiple sections
with open(csv_path, 'r') as f:
    lines = f.readlines()
    print(f"\nTotal lines in file: {len(lines)}")
    print("First 10 lines:")
    for i, line in enumerate(lines[:10]):
        print(f"Line {i+1}: {repr(line)}")