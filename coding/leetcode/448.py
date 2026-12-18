from typing import *


class Solution:
    # Idea: every value in 1..n that never shows up in nums is missing.
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        seen = set(nums)
        return [i for i in range(1, len(nums) + 1) if i not in seen]
