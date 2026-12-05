from typing import *

class Solution:
    # Rot spreads one step per minute from every rotten orange at once.
    # Find the minute at which the last fresh orange turns rotten.
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        board = [row[:] for row in grid]
        minutes = 0
        while True:
            to_rot = []
            for r in range(rows):
                for c in range(cols):
                    if board[r][c] != 1:
                        continue
                    for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                        if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == 2:
                            to_rot.append((r, c))
                            break
            if not to_rot:
                break
            for r, c in to_rot:
                board[r][c] = 2
            minutes += 1
        if any(1 in row for row in board):
            return -1
        return minutes
