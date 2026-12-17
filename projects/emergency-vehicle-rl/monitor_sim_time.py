import os
import sys
sys.path.append('D:/preksha/sumo-rl-main')

from sumo_rl import SumoEnvironment

# Create environment with very short simulation time
env = SumoEnvironment(
    net_file='sumo_rl/nets/single-intersection/single-intersection.net.xml',
    route_file='sumo_rl/nets/single-intersection/single-intersection.rou.xml',
    out_csv_name='outputs/single-intersection/monitor_sim_time',
    use_gui=False,
    num_seconds=1000,  # 1000 seconds (longer to see the pattern)
    delta_time=5,    # 5 seconds between actions
    add_system_info=True,
    single_agent=True
)

print(f"Environment settings:")
print(f"  sim_max_time: {env.sim_max_time}")
print(f"  delta_time: {env.delta_time}")

# Reset
initial_state, info = env.reset()
print(f"\nAfter reset: sim_step = {env.sim_step}")

# Take a few steps and monitor the simulation time progression
for i in range(5):
    start_time = env.sim_step
    print(f"\nStep {i+1} (before): sim_step = {start_time:.1f}")
    
    obs, reward, terminated, truncated, info = env.step(action=0)
    
    end_time = env.sim_step
    time_elapsed = end_time - start_time
    print(f"Step {i+1} (after):  sim_step = {end_time:.1f}, elapsed = {time_elapsed:.1f}s")
    
    # Check if we should have stopped
    if end_time >= env.sim_max_time:
        print(f"  Should stop now! (sim_step >= sim_max_time)")
        break
    
    if truncated:
        print(f"  Simulation ended!")
        break

print(f"\nFinal state:")
print(f"  Final sim_step: {env.sim_step}")
print(f"  sim_max_time: {env.sim_max_time}")

env.close()

# Check the CSV to see the actual time steps recorded
import pandas as pd
try:
    df = pd.read_csv('outputs/single-intersection/monitor_sim_time_conn0_ep1.csv')
    print(f"\nCSV info:")
    print(f"  Shape: {df.shape}")
    print(f"  First few 'step' values:")
    print(df['step'].head(10))
    print(f"  Last few 'step' values:")
    print(df['step'].tail(5))
except Exception as e:
    print(f"Error reading CSV: {e}")

print("\nMonitor completed")