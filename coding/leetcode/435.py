from typing import *


class Solution:
    # Time: O(n log n) for sorting, Space: O(n) for the sorted copy.
    # Touching intervals like [1,2] and [2,3] do not overlap.
    # Idea: keep as many non-overlapping intervals as possible;
    # the answer is the total count minus the number we can keep.
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0
        # Greedy: sort by end, always keep the interval that ends earliest.
        intervals = sorted(intervals, key=lambda x: x[1])
        last_end = intervals[0][1]
        removed = 0
        for i in range(1, len(intervals)):
            if intervals[i][0] < last_end:
                removed += 1
            else:
                last_end = intervals[i][1]
        return removed


if __name__ == "__main__":
    s = Solution()
    assert s.eraseOverlapIntervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
    assert s.eraseOverlapIntervals([[1, 2], [1, 2], [1, 2]]) == 2
    assert s.eraseOverlapIntervals([[1, 2], [2, 3]]) == 0
    assert s.eraseOverlapIntervals([]) == 0
    assert s.eraseOverlapIntervals([[5, 6]]) == 0
    assert s.eraseOverlapIntervals([[1, 100], [11, 22], [1, 11], [2, 12]]) == 2
    assert s.eraseOverlapIntervals([[-5, -1], [-3, 0], [0, 4]]) == 1
    print("all tests passed")
