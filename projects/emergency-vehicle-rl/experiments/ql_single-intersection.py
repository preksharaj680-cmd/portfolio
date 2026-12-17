import argparse
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from sumo_rl import SumoEnvironment
from sumo_rl.agents import QLAgent
from sumo_rl.exploration import EpsilonGreedy
from sumo_rl.environment.observations import (
    DefaultObservationFunction,
    V2XObservationFunction,
)

if __name__ == "__main__":
    prs = argparse.ArgumentParser(
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
        description="Q-Learning Single-Intersection",
    )
    prs.add_argument(
        "-route",
        dest="route",
        type=str,
        default="sumo_rl/nets/single-intersection/single-intersection.rou.xml",
        help="Route definition xml file.\n",
    )
    prs.add_argument("-a", dest="alpha", type=float, default=0.1, required=False, help="Alpha learning rate.\n")
    prs.add_argument("-g", dest="gamma", type=float, default=0.99, required=False, help="Gamma discount rate.\n")
    prs.add_argument("-e", dest="epsilon", type=float, default=0.05, required=False, help="Epsilon.\n")
    prs.add_argument("-me", dest="min_epsilon", type=float, default=0.005, required=False, help="Minimum epsilon.\n")
    prs.add_argument("-d", dest="decay", type=float, default=1.0, required=False, help="Epsilon decay.\n")
    prs.add_argument("-mingreen", dest="min_green", type=int, default=10, required=False, help="Minimum green time.\n")
    prs.add_argument("-maxgreen", dest="max_green", type=int, default=50, required=False, help="Maximum green time.\n")
    prs.add_argument("-gui", action="store_true", default=False, help="Run with visualization on SUMO.\n")
    prs.add_argument("-fixed", action="store_true", default=False, help="Run with fixed timing traffic signals.\n")
    prs.add_argument("-ns", dest="ns", type=int, default=42, required=False, help="Fixed green time for NS.\n")
    prs.add_argument("-we", dest="we", type=int, default=42, required=False, help="Fixed green time for WE.\n")
    prs.add_argument("-s", dest="seconds", type=int, default=100000, required=False, help="Number of simulation seconds.\n")
    prs.add_argument("-v", action="store_true", default=False, help="Print experience tuple.\n")
    prs.add_argument("--plot", action="store_true", default=False, help="Plot results at the end of the simulation.\n")
    prs.add_argument("-runs", dest="runs", type=int, default=1, help="Number of runs.\n")
    prs.add_argument(
        "--obs",
        dest="obs",
        type=str,
        choices=["default", "v2x"],
        default="default",
        help="Observation type: 'default' or 'v2x' (adds V2X features).\n",
    )
    # Console output and extra SUMO args
    prs.add_argument("--quiet", action="store_true", default=False, help="Reduce SUMO console output (disable warnings).\n")
    prs.add_argument(
        "--sumo-cmd",
        dest="sumo_cmd",
        type=str,
        default=None,
        help='Extra SUMO command args, e.g. "--no-step-log true --duration-log.disable true".\n',
    )
    # Disable expensive metrics if you want faster runs
    prs.add_argument("--no-system-info", action="store_true", default=False, help="Disable system-level metrics to speed up.\n")
    prs.add_argument("--no-per-agent-info", action="store_true", default=False, help="Disable per-agent metrics to speed up.\n")

    args = prs.parse_args()

    # Windows-safe timestamp (no spaces or colons)
    experiment_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    out_csv = f"outputs/single-intersection/{experiment_time}_alpha{args.alpha}_gamma{args.gamma}_eps{args.epsilon}_decay{args.decay}"

    obs_class = V2XObservationFunction if args.obs == "v2x" else DefaultObservationFunction

    env = SumoEnvironment(
        net_file="sumo_rl/nets/single-intersection/single-intersection.net.xml",
        route_file=args.route,
        out_csv_name=out_csv,
        use_gui=args.gui,
        num_seconds=args.seconds,
        min_green=args.min_green,
        max_green=args.max_green,
        sumo_warnings=not args.quiet,
        additional_sumo_cmd=args.sumo_cmd,
        add_system_info=not args.no_system_info,
        add_per_agent_info=not args.no_per_agent_info,
        observation_class=obs_class,
        single_agent=True
    )

    for run in range(1, args.runs + 1):
        initial_state, info = env.reset()
        ts_id = env.ts_ids[0]

        ql_agent = QLAgent(
            starting_state=env.encode(initial_state, ts_id),
            state_space=env.observation_space,
            action_space=env.action_space,
            alpha=args.alpha,
            gamma=args.gamma,
            exploration_strategy=EpsilonGreedy(
                initial_epsilon=args.epsilon, min_epsilon=args.min_epsilon, decay=args.decay
            ),
        )

        done = False
        truncated = False

        if args.fixed:
            while not (done or truncated):
                s, r, done, truncated, info = env.step(None)
        else:
            while not (done or truncated):
                action = ql_agent.act()
                s, r, done, truncated, info = env.step(action=action)

                if args.v:
                    print("s=", s, "r=", r)

                ql_agent.learn(next_state=env.encode(s, ts_id), reward=r)

        env.save_csv(out_csv, run)

    env.close()

    if args.plot:
        df = pd.read_csv(out_csv)
        df.set_index('step', inplace=True)
        df['system_total_stopped'].plot()
        plt.show()
        df['system_total_waiting_time'].plot()
        plt.show()