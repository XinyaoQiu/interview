from typing import *


class Solution:
    # House Robber II: houses form a circle, so the first and last are adjacent.
    # Idea: answer is the best of robbing houses [0, n-2] or [1, n-1] in a line.
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        return max(self.rob_line(nums[:-1]), self.rob_line(nums[1:]))

    def rob_line(self, nums: List[int]) -> int:
        prev, cur = 0, 0
        for x in nums:
            prev, cur = cur, max(cur, prev + x)
        return cur
