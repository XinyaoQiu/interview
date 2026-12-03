from typing import *
from functools import lru_cache


class Solution:
    # Idea: find the longest path of strictly increasing values,
    # moving up, down, left or right from cell to cell.
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        if not matrix or not matrix[0]:
            return 0
        m, n = len(matrix), len(matrix[0])

        @lru_cache(maxsize=None)
        def dfs(r, c):
            best = 1
            for x, y in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= x < m and 0 <= y < n and matrix[x][y] > matrix[r][c]:
                    best = max(best, 1 + dfs(x, y))
            return best

        return max(dfs(r, c) for r in range(m) for c in range(n))
