import os
import sys
sys.path.append('D:/preksha/sumo-rl-main')

from sumo_rl import SumoEnvironment

# Create environment with very short simulation time
env = SumoEnvironment(
    net_file='sumo_rl/nets/single-intersection/single-intersection.net.xml',
    route_file='sumo_rl/nets/single-intersection/single-intersection.rou.xml',
    out_csv_name='outputs/single-intersection/check_sim_start',
    use_gui=False,
    num_seconds=10,  # 10 seconds
    add_system_info=True,
    single_agent=True
)

print(f"Before reset:")
print(f"  sim_max_time: {env.sim_max_time}")
print(f"  begin_time: {env.begin_time}")

# Reset and immediately check the simulation time
initial_state, info = env.reset()
print(f"\nAfter reset:")
print(f"  sim_step: {env.sim_step}")
print(f"  info['step']: {info.get('step', 'not found')}")

# Check the SUMO simulation time directly
if env.sumo:
    sumo_time = env.sumo.simulation.getTime()
    print(f"  Direct SUMO time: {sumo_time}")

# Take just one step to see what happens
obs, reward, terminated, truncated, info = env.step(action=0)
print(f"\nAfter first step:")
print(f"  sim_step: {env.sim_step}")
print(f"  truncated: {truncated}")
print(f"  sim_step >= sim_max_time: {env.sim_step >= env.sim_max_time}")

env.close()
print("\nCheck completed")