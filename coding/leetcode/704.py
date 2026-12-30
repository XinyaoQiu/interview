from typing import *


class Solution:
    # Binary search on a sorted array: shrink the range by half each step.
    # Time: O(log n), Space: O(1)
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            # Avoids overflow in other languages; harmless in Python.
            mid = lo + (hi - lo) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return -1
