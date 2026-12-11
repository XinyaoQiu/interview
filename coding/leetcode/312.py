from typing import *


class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        # Interval DP: pick which balloon bursts last inside an open interval,
        # so its neighbors are exactly the two interval boundaries.
        values = [1] + nums + [1]
        n = len(values)
        dp = [[0] * n for _ in range(n)]
        for length in range(2, n):
            for left in range(n - length):
                right = left + length
                for last in range(left + 1, right):
                    coins = values[left] * values[last] * values[right]
                    total = dp[left][last] + coins + dp[last][right]
                    dp[left][right] = max(dp[left][right], total)
        return dp[0][n - 1]
