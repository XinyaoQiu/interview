from typing import *


class Solution:
    # Idea: find the longest path of strictly increasing values,
    # moving up, down, left or right from cell to cell.
    # Approach: treat each move to a larger neighbor as an edge of a DAG.
    # Start from cells with no smaller neighbor and peel the graph layer
    # by layer; the number of layers is the longest path length.
    # Time O(rows * cols): each cell and its 4 edges are processed once.
    # Space O(rows * cols): for the counts and the current layer.
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        if not matrix or not matrix[0]:
            return 0
        rows, cols = len(matrix), len(matrix[0])

        def neighbors(r, c):
            for x, y in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= x < rows and 0 <= y < cols:
                    yield x, y

        smaller_count = [[0] * cols for _ in range(rows)]
        for r in range(rows):
            for c in range(cols):
                for x, y in neighbors(r, c):
                    if matrix[x][y] < matrix[r][c]:
                        smaller_count[r][c] += 1

        layer = [(r, c) for r in range(rows) for c in range(cols) if smaller_count[r][c] == 0]
        length = 0
        while layer:
            length += 1
            next_layer = []
            for r, c in layer:
                for x, y in neighbors(r, c):
                    if matrix[x][y] > matrix[r][c]:
                        smaller_count[x][y] -= 1
                        if smaller_count[x][y] == 0:
                            next_layer.append((x, y))
            layer = next_layer
        return length


if __name__ == "__main__":
    s = Solution()
    assert s.longestIncreasingPath([[9, 9, 4], [6, 6, 8], [2, 1, 1]]) == 4
    assert s.longestIncreasingPath([[3, 4, 5], [3, 2, 6], [2, 2, 1]]) == 4
    assert s.longestIncreasingPath([[1]]) == 1
    assert s.longestIncreasingPath([]) == 0
    assert s.longestIncreasingPath([[7, 7], [7, 7]]) == 1
    assert s.longestIncreasingPath([[1, 2, 3, 4]]) == 4
    assert s.longestIncreasingPath([[4], [3], [2], [1]]) == 4
    # Snake-shaped 200 x 200 grid: one path through every cell.
    snake = [[r * 200 + (c if r % 2 == 0 else 199 - c) for c in range(200)] for r in range(200)]
    assert s.longestIncreasingPath(snake) == 40000
    print("all tests passed")
