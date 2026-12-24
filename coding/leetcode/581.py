from typing import *


class Solution:
    # Time O(n), space O(1). Already sorted input gives right = -1, left = 0 -> 0.
    # Idea: scan left to right tracking the running max; any element below it
    # must be inside the range (right end). Scan right to left tracking the
    # running min; any element above it is inside the range (left end).
    def findUnsortedSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        left, right = 0, -1
        high, low = float("-inf"), float("inf")
        for i in range(n):
            if nums[i] < high:
                right = i
            else:
                high = nums[i]
            j = n - 1 - i
            if nums[j] > low:
                left = j
            else:
                low = nums[j]
        return right - left + 1
