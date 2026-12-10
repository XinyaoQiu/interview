from typing import *


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # The hours needed never increase as the speed grows,
        # so binary search for the smallest speed that finishes within h.
        left, right = 1, max(piles)
        while left < right:
            mid = (left + right) // 2
            hours = sum((pile + mid - 1) // mid for pile in piles)
            if hours <= h:
                right = mid
            else:
                left = mid + 1
        return left

# Time: O(n log m), where n is the number of piles and m is the largest pile.
# Space: O(1).


if __name__ == "__main__":
    s = Solution()
    assert s.minEatingSpeed([3, 6, 7, 11], 8) == 4
    assert s.minEatingSpeed([30, 11, 23, 4, 20], 5) == 30
    assert s.minEatingSpeed([30, 11, 23, 4, 20], 6) == 23
    assert s.minEatingSpeed([1], 1) == 1
    assert s.minEatingSpeed([1000000000], 2) == 500000000
    print("All tests passed")
