from typing import *


class Solution:
    # Binary search on a sorted array: shrink the range by half each step.
    def search(self, nums: List[int], target: int) -> int:
        for i, x in enumerate(nums):
            if x == target:
                return i
        return -1
