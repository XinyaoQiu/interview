from typing import *


# A car can never pass the one ahead of it, so it merges into that fleet if,
# driving freely, it would reach the target no later than the car ahead.
#
# Scanning from the front, only the slowest arrival time seen so far matters:
# each car that exceeds it starts a new fleet.
# Time: O(n log n) for sorting. Space: O(n) for the sorted pairs.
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


if __name__ == "__main__":
    solution = Solution()

    assert solution.carFleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]) == 3
    assert solution.carFleet(10, [3], [3]) == 1
    assert solution.carFleet(100, [0, 2, 4], [4, 2, 1]) == 1

    # Meeting exactly at the target still counts as one fleet.
    assert solution.carFleet(10, [6, 8], [2, 1]) == 1
    # Same speed, so the cars never meet.
    assert solution.carFleet(10, [0, 4, 8], [1, 1, 1]) == 3

    print("all tests passed")
