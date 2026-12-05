from typing import *
from collections import deque

class Solution:
    # Rot spreads one step per minute from every rotten orange at once.
    # Find the minute at which the last fresh orange turns rotten.
    #
    # Approach: multi-source BFS. All initially rotten oranges start in the
    # queue, and each BFS level corresponds to one minute. Counting fresh
    # oranges lets us stop early and detect unreachable ones.
    # The input grid is copied so the caller's data is not modified.
    #
    # Time:  O(m * n), each cell is enqueued at most once.
    # Space: O(m * n) for the board copy and the queue.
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


if __name__ == "__main__":
    solution = Solution()
    cases = [
        ([[2, 1, 1], [1, 1, 0], [0, 1, 1]], 4),
        ([[2, 1, 1], [0, 1, 1], [1, 0, 1]], -1),
        ([[0, 2]], 0),
        ([[0]], 0),
        ([[1]], -1),
        ([[2, 2], [2, 2]], 0),
        ([[2, 1, 1, 1, 2]], 2),
        ([[2], [1], [1], [1]], 3),
    ]
    for grid, expected in cases:
        original = [row[:] for row in grid]
        result = solution.orangesRotting(grid)
        assert result == expected, (original, result, expected)
        assert grid == original
    print("all tests passed")
