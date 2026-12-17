import os
import sys
sys.path.append('D:/preksha/sumo-rl-main')

from sumo_rl import SumoEnvironment

# Create environment with very short simulation time
env = SumoEnvironment(
    net_file='sumo_rl/nets/single-intersection/single-intersection.net.xml',
    route_file='sumo_rl/nets/single-intersection/single-intersection.rou.xml',
    out_csv_name='outputs/single-intersection/ultra_simple_test',
    use_gui=False,
    num_seconds=10,  # Very short - just 10 seconds!
    add_system_info=True,
    single_agent=True,
    additional_sumo_cmd="--no-step-log"
)

print(f"Environment created")
print(f"sim_max_time: {env.sim_max_time}")
print(f"delta_time: {env.delta_time}")
print(f"begin_time: {env.begin_time}")

# Reset
initial_state, info = env.reset()
print(f"After reset - sim_step: {env.sim_step}")
print(f"Initial info: {info}")

# Run the simulation
done = False
while not done:
    action = 0  # Or some other valid action
    obs, reward, terminated, truncated, info = env.step(action)
    done = terminated or truncated
    print(f"sim_step: {env.sim_step}, reward: {reward}, done: {done}")

# Save and close
env.save_csv('outputs/single-intersection/ultra_simple_test', 1)
env.close()
print("Test completed")