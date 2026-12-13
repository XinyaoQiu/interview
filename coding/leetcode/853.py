from typing import *


# A car can never pass the one ahead of it, so it merges into that fleet if,
# driving freely, it would reach the target no later than the car ahead.
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = 0
        slowest = 0.0
        # Visit cars from closest to the target to farthest.
        for pos, spd in sorted(zip(position, speed), reverse=True):
            time = (target - pos) / spd
            # Arriving later than every fleet ahead means it cannot catch up.
            if time > slowest:
                fleets += 1
                slowest = time
        return fleets
