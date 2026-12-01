from typing import *


class Solution:
    # Idea: the matrix is sorted row by row, so it behaves like one sorted list.
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for row in matrix:
            if row and row[0] <= target <= row[-1]:
                return target in row
        return False
