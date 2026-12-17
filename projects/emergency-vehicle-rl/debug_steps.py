import os
import sys
sys.path.append('D:/preksha/sumo-rl-main')

from sumo_rl import SumoEnvironment

# Create environment with very short simulation time and custom delta_time
env = SumoEnvironment(
    net_file='sumo_rl/nets/single-intersection/single-intersection.net.xml',
    route_file='sumo_rl/nets/single-intersection/single-intersection.rou.xml',
    out_csv_name='outputs/single-intersection/debug_steps',
    use_gui=False,
    num_seconds=100,  # 100 seconds (longer to see the pattern)
    delta_time=10,    # 10 seconds between actions
    add_system_info=True,
    single_agent=True
)

print(f"Environment settings:")
print(f"  sim_max_time: {env.sim_max_time}")
print(f"  delta_time: {env.delta_time}")

# Reset
initial_state, info = env.reset()
print(f"\nAfter reset:")
print(f"  sim_step: {env.sim_step}")

# Take a few steps and monitor the simulation time progression
for i in range(3):
    start_time = env.sim_step
    obs, reward, terminated, truncated, info = env.step(action=0)
    end_time = env.sim_step
    time_elapsed = end_time - start_time
    print(f"Step {i+1}: Started at {start_time:.1f}s, ended at {end_time:.1f}s, elapsed: {time_elapsed:.1f}s")
    
    if truncated:
        print(f"  Simulation ended!")
        break

print(f"\nFinal state:")
print(f"  Total steps taken: {len(env.metrics)}")
print(f"  Final sim_step: {env.sim_step}")

# Save and check the CSV
env.save_csv('outputs/single-intersection/debug_steps', 1)
env.close()

# Check the CSV
import pandas as pd
try:
    df = pd.read_csv('outputs/single-intersection/debug_steps_conn0_ep1.csv')
    print(f"\nCSV info:")
    print(f"  Shape: {df.shape}")
    print(f"  Columns: {list(df.columns)}")
    print(f"  First few 'step' values:")
    print(df['step'].head())
except Exception as e:
    print(f"Error reading CSV: {e}")

print("Debug completed")