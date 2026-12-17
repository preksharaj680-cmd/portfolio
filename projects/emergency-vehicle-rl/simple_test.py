import os
import sys
sys.path.append('D:/preksha/sumo-rl-main')

from sumo_rl import SumoEnvironment
from sumo_rl.agents import QLAgent
from sumo_rl.exploration import EpsilonGreedy

# Create environment with system info enabled
env = SumoEnvironment(
    net_file='sumo_rl/nets/single-intersection/single-intersection.net.xml',
    route_file='sumo_rl/nets/single-intersection/single-intersection.rou.xml',
    out_csv_name='outputs/single-intersection/simple_test',
    use_gui=False,
    num_seconds=100,  # Short test
    add_system_info=True,  # Enable system metrics
    add_per_agent_info=False
)

print("Environment created with add_system_info=True")
print(f"add_system_info: {env.add_system_info}")

# Run a few steps
obs = env.reset()
print(f"Initial observation keys: {list(obs.keys()) if isinstance(obs, dict) else 'Not a dict'}")

# Take a few steps
for i in range(5):
    actions = {ts: 0 for ts in env.traffic_signals}
    obs, rewards, done, info = env.step(actions)
    print(f"Step {i+1} info keys: {list(info.keys()) if isinstance(info, dict) else 'Not a dict'}")
    if i == 0:
        print(f"First info content: {info}")

# Check metrics
print(f"\nMetrics keys: {list(env.metrics.keys()) if env.metrics else 'No metrics'}")
if env.metrics:
    print(f"First metric entry: {env.metrics[0] if len(env.metrics) > 0 else 'No entries'}")

# Save CSV
env.save_csv('outputs/single-intersection/simple_test', 0)
print("CSV saved")

env.close()
print("Test completed")