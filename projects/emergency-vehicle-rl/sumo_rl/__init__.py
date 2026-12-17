"""Import all the necessary modules for the sumo_rl package."""

from gymnasium.envs.registration import register

from sumo_rl.environment.env import (
    ObservationFunction,
    SumoEnvironment,
    TrafficSignal,
    env,
    parallel_env,
)
from sumo_rl.environment.resco_envs import (
    arterial4x4,
    cologne1,
    cologne3,
    cologne8,
    grid4x4,
    ingolstadt1,
    ingolstadt7,
    ingolstadt21,
)


__version__ = "1.4.5"

register(
    id="sumo-rl-v0",
    entry_point="sumo_rl.environment.env:SumoEnvironment",
)
