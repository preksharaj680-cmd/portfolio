import os
import sys
sys.path.append('D:/preksha/sumo-rl-main')

from sumo_rl import SumoEnvironment

# Create environment
env = SumoEnvironment(
    net_file='sumo_rl/nets/single-intersection/single-intersection.net.xml',
    route_file='sumo_rl/nets/single-intersection/single-intersection.rou.xml',
    out_csv_name='outputs/single-intersection/test_sim_step',
    use_gui=False,
    num_seconds=10,  # 10 seconds
    add_system_info=True,
    single_agent=True
)

print(f"Before reset:")
print(f"  sim_max_time: {env.sim_max_time}")
print(f"  begin_time: {env.begin_time}")
print(f"  delta_time: {env.delta_time}")
print(f"  sumo object exists: {env.sumo is not None}")

try:
    print(f"  sim_step: {env.sim_step}")
except Exception as e:
    print(f"  sim_step error: {e}")

# Reset
initial_state, info = env.reset()
print(f"\nAfter reset:")
print(f"  sim_step: {env.sim_step}")
print(f"  Episode: {env.episode}")
print(f"  sumo object exists: {env.sumo is not None}")

# Take one step
obs, reward, terminated, truncated, info = env.step(action=0)
print(f"\nAfter first step:")
print(f"  sim_step: {env.sim_step}")
print(f"  truncated: {truncated}")
print(f"  sim_step >= sim_max_time: {env.sim_step >= env.sim_max_time}")

# Take more steps until simulation should end
step_count = 1
while not truncated and step_count < 20:  # Safety limit
    obs, reward, terminated, truncated, info = env.step(action=0)
    step_count += 1
    print(f"Step {step_count}: sim_step={env.sim_step}, truncated={truncated}")
    
    if env.sim_step >= env.sim_max_time:
        print(f"  Should stop now!")
        break

print(f"\nFinal state after {step_count} steps:")
print(f"  sim_step: {env.sim_step}")
print(f"  truncated: {truncated}")
print(f"  sim_max_time: {env.sim_max_time}")

env.close()
print("Test completed")