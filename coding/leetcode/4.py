from typing import *

# Median of two sorted arrays.
# Idea: the median splits the combined elements into a left half and a right half.
# Binary search how many elements of the shorter array go into the left half.
#
# Time: O(log(min(m, n))), Space: O(1).
# The partition is valid when a_left <= b_right and b_left <= a_right.
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if not nums1 and not nums2:
            return 0.0
        short, long = nums1, nums2
        if len(short) > len(long):
            short, long = long, short
        m, n = len(short), len(long)
        half = (m + n + 1) // 2
        lo, hi = 0, m
        while lo <= hi:
            i = (lo + hi) // 2  # elements taken from short
            j = half - i        # elements taken from long
            a_left = short[i - 1] if i > 0 else float("-inf")
            a_right = short[i] if i < m else float("inf")
            b_left = long[j - 1] if j > 0 else float("-inf")
            b_right = long[j] if j < n else float("inf")
            if a_left <= b_right and b_left <= a_right:
                if (m + n) % 2 == 1:
                    return float(max(a_left, b_left))
                return (max(a_left, b_left) + min(a_right, b_right)) / 2
            if a_left > b_right:
                hi = i - 1
            else:
                lo = i + 1
        return 0.0


if __name__ == "__main__":
    s = Solution()
    assert s.findMedianSortedArrays([1, 3], [2]) == 2.0
    assert s.findMedianSortedArrays([1, 2], [3, 4]) == 2.5
    assert s.findMedianSortedArrays([0, 0], [0, 0]) == 0.0
    # edge cases: one empty array, single elements, negatives, disjoint ranges
    assert s.findMedianSortedArrays([], [1]) == 1.0
    assert s.findMedianSortedArrays([2], []) == 2.0
    assert s.findMedianSortedArrays([], [2, 3]) == 2.5
    assert s.findMedianSortedArrays([-5, -3], [-4]) == -4.0
    assert s.findMedianSortedArrays([1, 2, 3], [10, 11, 12]) == 6.5
    assert s.findMedianSortedArrays([10, 11, 12], [1, 2, 3]) == 6.5
    # randomized check against a sort-based reference
    import random
    for _ in range(500):
        x = sorted(random.randint(-20, 20) for _ in range(random.randint(0, 8)))
        y = sorted(random.randint(-20, 20) for _ in range(random.randint(0, 8)))
        if not x and not y:
            continue
        z = sorted(x + y)
        k = len(z)
        expected = float(z[k // 2]) if k % 2 else (z[k // 2 - 1] + z[k // 2]) / 2
        assert s.findMedianSortedArrays(x, y) == expected, (x, y)
    print("all tests passed")
