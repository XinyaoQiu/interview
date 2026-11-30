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


if __name__ == "__main__":
    s = Solution()
    assert s.rob([2, 3, 2]) == 3
    assert s.rob([1, 2, 3, 1]) == 4
    assert s.rob([1, 2, 3]) == 3
    assert s.rob([5]) == 5
    assert s.rob([1, 2]) == 2
    assert s.rob([200, 3, 140, 20, 10]) == 340
    print("all tests passed")
