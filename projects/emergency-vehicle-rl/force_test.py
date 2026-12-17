import subprocess
import sys

# Run the script with explicit system info enabled
result = subprocess.run([
    sys.executable, 
    "experiments/ql_single-intersection.py",
    "-route", "sumo_rl/nets/single-intersection/single-intersection.rou.xml",
    "--plot",
    "-s", "500"  # Short run for testing
], capture_output=True, text=True, cwd="d:\\preksha\\sumo-rl-main")

print("STDOUT:")
print(result.stdout)
print("\nSTDERR:")
print(result.stderr)
print(f"\nReturn code: {result.returncode}")

# Check if new CSV was generated
import os
import pandas as pd

csv_files = [f for f in os.listdir("outputs/single-intersection") if f.endswith('.csv')]
latest_csv = sorted(csv_files)[-1]
csv_path = f"outputs/single-intersection/{latest_csv}"

print(f"\nChecking latest CSV: {csv_path}")
try:
    df = pd.read_csv(csv_path)
    print(f"Columns: {list(df.columns)}")
    print(f"Shape: {df.shape}")
except Exception as e:
    print(f"Error reading CSV: {e}")