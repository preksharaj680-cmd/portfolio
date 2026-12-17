import pandas as pd
import matplotlib.pyplot as plt
import os

# Check what CSV files exist
csv_dir = "outputs/single-intersection"
csv_files = [f for f in os.listdir(csv_dir) if f.endswith('.csv')]
print("Available CSV files:")
for f in csv_files:
    print(f"  {f}")

# Try to read the most recent CSV file
if csv_files:
    latest_csv = sorted(csv_files)[-1]  # Get the last one alphabetically
    csv_path = os.path.join(csv_dir, latest_csv)
    print(f"\nReading: {csv_path}")
    
    try:
        df = pd.read_csv(csv_path)
        print(f"Columns: {list(df.columns)}")
        print(f"Shape: {df.shape}")
        print(f"First few rows:")
        print(df.head())
        
        # Check if we have the required columns
        if 'system_total_stopped' in df.columns:
            print("\nPlotting system_total_stopped...")
            df.set_index('step', inplace=True)
            df['system_total_stopped'].plot()
            plt.title('System Total Stopped')
            plt.xlabel('Step')
            plt.ylabel('Total Stopped')
            plt.savefig('system_total_stopped_plot.png')
            plt.show()
        else:
            print("\n'system_total_stopped' column not found in the CSV file.")
            
        if 'system_total_waiting_time' in df.columns:
            print("\nPlotting system_total_waiting_time...")
            df['system_total_waiting_time'].plot()
            plt.title('System Total Waiting Time')
            plt.xlabel('Step')
            plt.ylabel('Total Waiting Time')
            plt.savefig('system_total_waiting_time_plot.png')
            plt.show()
        else:
            print("\n'system_total_waiting_time' column not found in the CSV file.")
            
    except Exception as e:
        print(f"Error reading CSV: {e}")
else:
    print("No CSV files found in the directory.")