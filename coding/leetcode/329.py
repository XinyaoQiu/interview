from typing import *


class Solution:
    # Idea: find the longest path of strictly increasing values,
    # moving up, down, left or right from cell to cell.
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        if not matrix or not matrix[0]:
            return 0
        m, n = len(matrix), len(matrix[0])
        dirs = ((1, 0), (-1, 0), (0, 1), (0, -1))

        indeg = [[0] * n for _ in range(m)]
        for r in range(m):
            for c in range(n):
                for dr, dc in dirs:
                    x, y = r + dr, c + dc
                    if 0 <= x < m and 0 <= y < n and matrix[x][y] < matrix[r][c]:
                        indeg[r][c] += 1

        layer = [(r, c) for r in range(m) for c in range(n) if indeg[r][c] == 0]
        length = 0
        while layer:
            length += 1
            nxt = []
            for r, c in layer:
                for dr, dc in dirs:
                    x, y = r + dr, c + dc
                    if 0 <= x < m and 0 <= y < n and matrix[x][y] > matrix[r][c]:
                        indeg[x][y] -= 1
                        if indeg[x][y] == 0:
                            nxt.append((x, y))
            layer = nxt
        return length
