import os
import sys
sys.path.append('D:/preksha/sumo-rl-main')

from sumo_rl import SumoEnvironment

# Create environment with very short simulation time
env = SumoEnvironment(
    net_file='sumo_rl/nets/single-intersection/single-intersection.net.xml',
    route_file='sumo_rl/nets/single-intersection/single-intersection.rou.xml',
    out_csv_name='outputs/single-intersection/debug_sim_time',
    use_gui=False,
    num_seconds=10,  # 10 seconds
    add_system_info=True,
    single_agent=True
)

print(f"Environment created")
print(f"sim_max_time: {env.sim_max_time}")
print(f"begin_time: {env.begin_time}")
print(f"delta_time: {env.delta_time}")

# Reset
initial_state, info = env.reset()
print(f"After reset - sim_step: {env.sim_step}")
print(f"Episode: {env.episode}")

# Take a few steps and monitor the simulation time
for step in range(5):
    obs, reward, terminated, truncated, info = env.step(action=0)
    print(f"Step {step+1}: sim_step={env.sim_step}, truncated={truncated}, sim_max_time={env.sim_max_time}")
    
    # Check if we should have stopped
    if env.sim_step >= env.sim_max_time:
        print(f"SHOULD HAVE STOPPED: sim_step ({env.sim_step}) >= sim_max_time ({env.sim_max_time})")
        break

print("\nNow let's check what happens in _compute_dones:")
dones = env._compute_dones()
print(f"dones['__all__']: {dones['__all__']}")

# Let's manually check the condition
should_stop = env.sim_step >= env.sim_max_time
print(f"Manual check: sim_step >= sim_max_time = {should_stop}")

env.close()
print("Debug completed")