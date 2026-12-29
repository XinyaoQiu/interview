from typing import *


class Solution:
    # Idea: treat each row as the base of a histogram of consecutive '1's
    # above it, then find the largest rectangle in that histogram.
    # Time: O(m * n), Space: O(n)
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        if not matrix or not matrix[0]:
            return 0
        n = len(matrix[0])
        heights = [0] * n
        best = 0
        for row in matrix:
            for j in range(n):
                heights[j] = heights[j] + 1 if row[j] == "1" else 0
            best = max(best, self.largestRectangleArea(heights))
        return best

    def largestRectangleArea(self, heights: List[int]) -> int:
        # monotonic stack of indices with increasing heights;
        # the trailing 0 flushes everything left on the stack
        stack = []
        best = 0
        for i, h in enumerate(heights + [0]):
            while stack and heights[stack[-1]] >= h:
                height = heights[stack.pop()]
                left = stack[-1] if stack else -1
                best = max(best, height * (i - left - 1))
            stack.append(i)
        return best


if __name__ == "__main__":
    s = Solution()
    cases = [
        ([["1", "0", "1", "0", "0"], ["1", "0", "1", "1", "1"],
          ["1", "1", "1", "1", "1"], ["1", "0", "0", "1", "0"]], 6),
        ([["0"]], 0),
        ([["1"]], 1),
        ([["0", "0"], ["0", "0"]], 0),
        ([["1", "1"], ["1", "1"]], 4),
        ([["1", "1", "1", "1"]], 4),
        ([["1"], ["1"], ["0"], ["1"]], 2),
        ([], 0),
    ]
    for matrix, expected in cases:
        got = s.maximalRectangle(matrix)
        assert got == expected, (matrix, got, expected)
    print("all tests passed")
