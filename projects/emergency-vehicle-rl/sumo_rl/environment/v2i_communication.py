"""V2I Communication module for SUMO-RL.

This module implements Vehicle-to-Infrastructure (V2I) communication features
including emergency vehicle detection, signal override, and lane clearance logic.
"""

class V2ICommunication:
    def __init__(self, env):
        """Initialize V2I communication module.
        
        Args:
            env: SumoEnvironment instance
        """
        self.env = env
        self.sumo = env.sumo
        self._emergency_vehicles = set()
        self._overridden_signals = set()
    
    def detect_emergency_vehicles(self):
        """Detect emergency vehicles in the network with prefix 'ev_'."""
        vehicles = self.sumo.vehicle.getIDList()
        for vehicle_id in vehicles:
            if vehicle_id.startswith('ev_') and vehicle_id not in self._emergency_vehicles:
                self._emergency_vehicles.add(vehicle_id)
                return vehicle_id
        return None

    def check_proximity(self, vehicle_id, distance=30):
        """Check if emergency vehicle is within specified distance of any traffic signal.
        
        Args:
            vehicle_id: ID of the emergency vehicle
            distance: Detection radius in meters
        
        Returns:
            traffic_signal_id or None
        """
        if vehicle_id not in self._emergency_vehicles:
            return None
            
        vehicle_pos = self.sumo.vehicle.getPosition(vehicle_id)
        for ts in self.env.traffic_signals.values():
            ts_pos = self.sumo.junction.getPosition(ts.id)
            if self._calculate_distance(vehicle_pos, ts_pos) <= distance:
                return ts.id
        return None

    def override_signal(self, traffic_signal_id):
        """Override traffic signal to allow emergency vehicle passage.
        
        Args:
            traffic_signal_id: ID of the traffic signal to override
        """
        if traffic_signal_id not in self._overridden_signals:
            ts = self.env.traffic_signals[traffic_signal_id]
            ts.set_emergency_phase()
            self._overridden_signals.add(traffic_signal_id)

    def restore_signal(self, traffic_signal_id):
        """Restore normal operation of traffic signal after emergency vehicle passes.
        
        Args:
            traffic_signal_id: ID of the traffic signal to restore
        """
        if traffic_signal_id in self._overridden_signals:
            ts = self.env.traffic_signals[traffic_signal_id]
            ts.restore_normal_phase()
            self._overridden_signals.remove(traffic_signal_id)

    def _calculate_distance(self, pos1, pos2):
        """Calculate Euclidean distance between two positions."""
        return ((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)**0.5

    def update(self):
        """Update V2I communication status.
        
        This method should be called at each simulation step to:
        1. Detect new emergency vehicles
        2. Check proximity to traffic signals
        3. Override/restore signals as needed
        """
        # Detect new emergency vehicles
        ev_id = self.detect_emergency_vehicles()
        
        # Update existing emergency vehicles
        for ev_id in list(self._emergency_vehicles):
            if ev_id not in self.sumo.vehicle.getIDList():
                # Vehicle has left the simulation
                self._emergency_vehicles.remove(ev_id)
                continue
                
            # Check proximity and override signals
            ts_id = self.check_proximity(ev_id)
            if ts_id:
                self.override_signal(ts_id)
            
        # Restore signals if no emergency vehicles nearby
        for ts_id in list(self._overridden_signals):
            if not any(self.check_proximity(ev) == ts_id for ev in self._emergency_vehicles):
                self.restore_signal(ts_id)