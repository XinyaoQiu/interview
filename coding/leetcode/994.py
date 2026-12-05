from typing import *
from collections import deque

class Solution:
    # Rot spreads one step per minute from every rotten orange at once.
    # Find the minute at which the last fresh orange turns rotten.
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        board = [row[:] for row in grid]
        queue = deque()
        fresh = 0
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 2:
                    queue.append((r, c))
                elif board[r][c] == 1:
                    fresh += 1

        minutes = 0
        while queue and fresh:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == 1:
                        board[nr][nc] = 2
                        fresh -= 1
                        queue.append((nr, nc))
            minutes += 1
        return -1 if fresh else minutes
