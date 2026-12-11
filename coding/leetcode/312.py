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

# Time: O(n^3), where n is the number of balloons.
# Space: O(n^2) for the dp table.


if __name__ == "__main__":
    s = Solution()
    assert s.maxCoins([3, 1, 5, 8]) == 167
    assert s.maxCoins([1, 5]) == 10
    assert s.maxCoins([7]) == 7
    assert s.maxCoins([]) == 0
    assert s.maxCoins([0, 0]) == 0

    # Cross-check against trying every bursting order.
    from itertools import permutations

    def brute(nums):
        best = 0
        for order in permutations(range(len(nums))):
            alive = list(range(len(nums)))
            total = 0
            for i in order:
                pos = alive.index(i)
                left = nums[alive[pos - 1]] if pos > 0 else 1
                right = nums[alive[pos + 1]] if pos + 1 < len(alive) else 1
                total += left * nums[i] * right
                alive.pop(pos)
            best = max(best, total)
        return best

    for nums in ([2, 4, 3], [9, 76, 64, 21], [5, 0, 6, 1, 8]):
        assert s.maxCoins(nums) == brute(nums)
    print("All tests passed")
