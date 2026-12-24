from typing import *


class Solution:
    # Idea: compare with the sorted array; the mismatched range must be sorted.
    def findUnsortedSubarray(self, nums: List[int]) -> int:
        sorted_nums = sorted(nums)
        left, right = len(nums), -1
        for i, (a, b) in enumerate(zip(nums, sorted_nums)):
            if a != b:
                left = min(left, i)
                right = max(right, i)
        return right - left + 1 if right >= 0 else 0
