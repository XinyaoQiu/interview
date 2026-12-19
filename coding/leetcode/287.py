from typing import *


# Find the Duplicate Number: array of n + 1 integers in [1, n], exactly one
# value repeats. Find it without modifying the array.
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # Sort a copy and look for two equal neighbours.
        ordered = sorted(nums)
        for i in range(1, len(ordered)):
            if ordered[i] == ordered[i - 1]:
                return ordered[i]
        return -1
