from sumo_rl import SumoEnvironment
import pandas as pd

# Create a simple environment with system metrics enabled
env = SumoEnvironment(
    net_file="sumo_rl/nets/single-intersection/single-intersection.net.xml",
    route_file="sumo_rl/nets/single-intersection/single-intersection.rou.xml",
    out_csv_name="outputs/single-intersection/debug_test",
    use_gui=False,
    num_seconds=100,  # Short run for testing
    add_system_info=True,  # Explicitly enable system info
    add_per_agent_info=True,
    single_agent=True
)

print("Environment created successfully")
print(f"add_system_info: {env.add_system_info}")
print(f"add_per_agent_info: {env.add_per_agent_info}")

# Reset and take a few steps
initial_state, info = env.reset()
print(f"Initial info keys: {list(info.keys())}")

# Take a few steps and collect info
for i in range(5):
    s, r, done, truncated, info = env.step(action=0)  # Take action 0
    print(f"Step {i+1} info keys: {list(info.keys())}")
    if 'system_total_stopped' in info:
        print(f"  system_total_stopped: {info['system_total_stopped']}")
    if 'system_total_waiting_time' in info:
        print(f"  system_total_waiting_time: {info['system_total_waiting_time']}")

# Save CSV
env.save_csv("outputs/single-intersection/debug_test", 1)
env.close()

# Check what was saved
try:
    df = pd.read_csv("outputs/single-intersection/debug_test_conn0_ep1.csv")
    print(f"\nCSV columns: {list(df.columns)}")
    print(f"CSV shape: {df.shape}")
    print("First few rows:")
    print(df.head())
except FileNotFoundError:
    print("CSV file not found")
except Exception as e:
    print(f"Error reading CSV: {e}")