from typing import *


class Solution:
    # Idea: find the longest path of strictly increasing values,
    # moving up, down, left or right from cell to cell.
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        if not matrix or not matrix[0]:
            return 0
        m, n = len(matrix), len(matrix[0])

        def neighbors(r, c):
            for x, y in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= x < m and 0 <= y < n:
                    yield x, y

        indeg = [[0] * n for _ in range(m)]
        for r in range(m):
            for c in range(n):
                for x, y in neighbors(r, c):
                    if matrix[x][y] < matrix[r][c]:
                        indeg[r][c] += 1

        layer = [(r, c) for r in range(m) for c in range(n) if indeg[r][c] == 0]
        length = 0
        while layer:
            length += 1
            nxt = []
            for r, c in layer:
                for x, y in neighbors(r, c):
                    if matrix[x][y] > matrix[r][c]:
                        indeg[x][y] -= 1
                        if indeg[x][y] == 0:
                            nxt.append((x, y))
            layer = nxt
        return length
