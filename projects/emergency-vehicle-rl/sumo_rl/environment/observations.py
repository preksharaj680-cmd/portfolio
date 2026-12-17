"""Observation functions for traffic signals."""
from abc import abstractmethod

import numpy as np
from gymnasium import spaces

from .traffic_signal import TrafficSignal


class ObservationFunction:
    """Abstract base class for observation functions."""

    def __init__(self, ts: TrafficSignal):
        self.ts = ts

    @abstractmethod
    def __call__(self):
        pass

    @abstractmethod
    def observation_space(self):
        pass


class DefaultObservationFunction(ObservationFunction):
    """Default observation function for traffic signals."""

    def __init__(self, ts: TrafficSignal):
        super().__init__(ts)

    def __call__(self) -> np.ndarray:
        # one-hot phase, min_green flag, lane densities and queues
        phase_id = [1 if self.ts.green_phase == i else 0 for i in range(self.ts.num_green_phases)]
        min_green = [0 if self.ts.time_since_last_phase_change < self.ts.min_green + self.ts.yellow_time else 1]
        density = self.ts.get_lanes_density()
        queue = self.ts.get_lanes_queue()
        observation = np.array(phase_id + min_green + density + queue, dtype=np.float32)
        return observation

    def observation_space(self) -> spaces.Box:
        return spaces.Box(
            low=np.zeros(self.ts.num_green_phases + 1 + 2 * len(self.ts.lanes), dtype=np.float32),
            high=np.ones(self.ts.num_green_phases + 1 + 2 * len(self.ts.lanes), dtype=np.float32),
        )


class V2XObservationFunction(ObservationFunction):
    """V2X-aided observation function.

    Extends the default observation with per-incoming-lane V2X features:
    - nearest_dist_norm: nearest vehicle distance within RADIUS, normalized
    - avg_speed_norm: average speed within RADIUS, normalized by allowed speed
    - count_norm: vehicle count within RADIUS normalized by lane capacity proxy

    Observation layout:
    [phase_one_hot, min_green, lane_density..., lane_queue..., v2x_lane1(3), ..., v2x_laneN(3)]
    """

    RADIUS = 100.0  # meters around stop line considered "V2X range"

    def __init__(self, ts: TrafficSignal):
        super().__init__(ts)

    def __call__(self) -> np.ndarray:
        # Base features
        phase_id = [1 if self.ts.green_phase == i else 0 for i in range(self.ts.num_green_phases)]
        min_green = [0 if self.ts.time_since_last_phase_change < self.ts.min_green + self.ts.yellow_time else 1]
        density = self.ts.get_lanes_density()
        queue = self.ts.get_lanes_queue()

        # V2X features per lane
               # V2X features per lane
        v2x_feats = []
        for lane in self.ts.lanes:
            lane_len = self.ts.lanes_length[lane]
            veh_ids = self.ts.sumo.lane.getLastStepVehicleIDs(lane)

            dists = []
            speeds = []
            for vid in veh_ids:
                pos = self.ts.sumo.vehicle.getLanePosition(vid)  # from lane start (m)
                dist_to_stop = max(0.0, lane_len - pos)
                if dist_to_stop <= self.RADIUS:
                    dists.append(dist_to_stop)
                    v_speed = self.ts.sumo.vehicle.getSpeed(vid)
                    allowed = max(1e-3, self.ts.sumo.vehicle.getAllowedSpeed(vid))
                    speeds.append(min(1.0, max(0.0, v_speed / allowed)))

            if dists:
                nearest_norm = min(1.0, max(0.0, (self.RADIUS - min(dists)) / self.RADIUS))
                avg_speed_norm = float(np.mean(speeds)) if speeds else 0.0
                last_step_len = max(1e-3, self.ts.sumo.lane.getLastStepLength(lane))
                capacity_proxy = max(1.0, lane_len / (self.ts.MIN_GAP + last_step_len))
                count_norm = min(1.0, len(dists) / capacity_proxy)
            else:
                nearest_norm = 0.0
                avg_speed_norm = 0.0
                count_norm = 0.0

            v2x_feats.extend([nearest_norm, avg_speed_norm, count_norm])

        observation = np.array(phase_id + min_green + density + queue + v2x_feats, dtype=np.float32)
        return observation
    def observation_space(self) -> spaces.Box:
        base_dim = self.ts.num_green_phases + 1 + 2 * len(self.ts.lanes)
        v2x_dim = 3 * len(self.ts.lanes)
        dim = base_dim + v2x_dim
        return spaces.Box(low=np.zeros(dim, dtype=np.float32), high=np.ones(dim, dtype=np.float32))