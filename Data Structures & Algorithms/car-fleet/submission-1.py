class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Sort cars by position, closest to the target first
        cars = sorted(zip(position, speed), reverse=True)

        fleets = 0
        slowest_time = 0.0  # Arrival time of the fleet directly ahead

        for p, s in cars:
            # Time this car would need on its own to reach the target
            t = (target - p) / s

            # If it would arrive later than the fleet ahead, 
            # it never catches up and starts a new fleet; 
            # otherwise it joins the fleet ahead
            if t > slowest_time:
                fleets += 1
                slowest_time = t

        return fleets