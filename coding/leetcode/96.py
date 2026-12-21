from typing import *


class Solution:
    def numTrees(self, n: int) -> int:
        # Time: O(n^2), Space: O(n). The result is the n-th Catalan number.
        # dp[i] = number of structurally unique BSTs with i nodes.
        # Pick each root j: left subtree has j-1 nodes, right has i-j nodes.
        dp = [0] * (n + 1)
        dp[0] = 1
        for i in range(1, n + 1):
            for j in range(1, i + 1):
                dp[i] += dp[j - 1] * dp[i - j]
        return dp[n]


if __name__ == "__main__":
    s = Solution()
    assert s.numTrees(1) == 1
    assert s.numTrees(2) == 2
    assert s.numTrees(3) == 5
    assert s.numTrees(4) == 14
    assert s.numTrees(5) == 42
    assert s.numTrees(19) == 1767263190
    print("all tests passed")
