from typing import *


class Solution:
    # Idea: the matrix is sorted row by row, so it behaves like one sorted list.
    # Binary search on index in [0, m*n); row = idx // n, col = idx % n.
    # Time: O(log(m*n)), Space: O(1).
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
        m, n = len(matrix), len(matrix[0])
        lo, hi = 0, m * n - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            val = matrix[mid // n][mid % n]
            if val == target:
                return True
            if val < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return False
