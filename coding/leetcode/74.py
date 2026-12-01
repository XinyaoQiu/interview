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


if __name__ == "__main__":
    s = Solution()
    m = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    assert s.searchMatrix(m, 3) is True
    assert s.searchMatrix(m, 13) is False
    assert s.searchMatrix(m, 1) is True
    assert s.searchMatrix(m, 60) is True
    assert s.searchMatrix(m, 0) is False
    assert s.searchMatrix(m, 61) is False
    assert s.searchMatrix([[1]], 1) is True
    assert s.searchMatrix([[1]], 2) is False
    assert s.searchMatrix([[1], [3]], 3) is True
    assert s.searchMatrix([[]], 1) is False
    print("all tests passed")
