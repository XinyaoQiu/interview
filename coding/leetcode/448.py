from typing import *


class Solution:
    # Idea: values are in 1..n, so use the array itself as a presence marker.
    # For each value v, flip the sign of nums[v - 1]. Indexes that stay
    # positive correspond to numbers that never appeared.
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        for v in nums:
            idx = abs(v) - 1
            if nums[idx] > 0:
                nums[idx] = -nums[idx]
        return [i + 1 for i, v in enumerate(nums) if v > 0]
