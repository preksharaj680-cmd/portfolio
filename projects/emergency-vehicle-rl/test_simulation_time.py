import os
import sys
sys.path.append('D:/preksha/sumo-rl-main')

from sumo_rl import SumoEnvironment

# Create environment with very short simulation time
env = SumoEnvironment(
    net_file='sumo_rl/nets/single-intersection/single-intersection.net.xml',
    route_file='sumo_rl/nets/single-intersection/single-intersection.rou.xml',
    out_csv_name='outputs/single-intersection/test_sim_time',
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

# Take steps until simulation ends
step_count = 0
while True:
    obs, reward, terminated, truncated, info = env.step(action=0)
    step_count += 1
    
    if truncated:  # Simulation should end when sim_step >= sim_max_time
        print(f"Simulation ended at step {step_count}")
        print(f"Final sim_step: {env.sim_step}")
        print(f"Final truncated: {truncated}")
        break
    
    if step_count > 100:  # Safety break
        print(f"Safety break at step {step_count}")
        print(f"Current sim_step: {env.sim_step}")
        print(f"Current truncated: {truncated}")
        break

# Save and close
env.save_csv('outputs/single-intersection/test_sim_time', env.episode)
env.close()
print("Test completed")