from typing import *


# A car can never pass the one ahead of it, so it merges into that fleet if,
# driving freely, it would reach the target no later than the car ahead.
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = list(zip(position, speed))
        fleets = 0
        for pos, spd in cars:
            time = (target - pos) / spd
            # A car leads a fleet only if every car ahead arrives strictly sooner.
            if all((target - p) / s < time for p, s in cars if p > pos):
                fleets += 1
        return fleets
