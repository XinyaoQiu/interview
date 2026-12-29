from typing import *


class Solution:
    # Idea: treat each row as the base of a histogram of consecutive '1's
    # above it, then find the largest rectangle in that histogram.
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        if not matrix or not matrix[0]:
            return 0
        m, n = len(matrix), len(matrix[0])
        # width[i][j]: number of consecutive '1's ending at (i, j) in row i
        width = [[0] * n for _ in range(m)]
        best = 0
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == "1":
                    width[i][j] = (width[i][j - 1] if j > 0 else 0) + 1
                    # extend upward, shrinking the width as needed
                    w = width[i][j]
                    for k in range(i, -1, -1):
                        w = min(w, width[k][j])
                        if w == 0:
                            break
                        best = max(best, w * (i - k + 1))
        return best
