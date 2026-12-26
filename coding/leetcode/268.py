from typing import *

# Missing Number: nums holds n distinct numbers from [0, n]; find the missing one.
# Idea: the sum 0..n is known, so the missing number is expected sum minus actual sum.


class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        return n * (n + 1) // 2 - sum(nums)
