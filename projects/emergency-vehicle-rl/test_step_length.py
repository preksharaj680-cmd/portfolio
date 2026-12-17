import gymnasium as gym

env = gym.make('sumo-rl-v0',
                net_file='sumo_rl/nets/single-intersection/single-intersection.net.xml',
                route_file='sumo_rl/nets/single-intersection/single-intersection.rou.xml',
                use_gui=False,
                num_seconds=10)

print(f"delta_time: {env.delta_time}")