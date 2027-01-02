from typing import *


class Solution:
    # Idea: keep as many non-overlapping intervals as possible;
    # the answer is the total count minus the number we can keep.
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # First version: DP like longest chain, dp[i] = most intervals kept ending at i.
        if not intervals:
            return 0
        intervals = sorted(intervals)
        n = len(intervals)
        dp = [1] * n
        for i in range(n):
            for j in range(i):
                if intervals[j][1] <= intervals[i][0]:
                    dp[i] = max(dp[i], dp[j] + 1)
        return n - max(dp)
