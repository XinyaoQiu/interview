from typing import *


class Solution:
    # Binary search on a sorted array: shrink the range by half each step.
    # Time: O(log n), Space: O(1)
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            # Avoids overflow in other languages; harmless in Python.
            mid = lo + (hi - lo) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert s.search([-1, 0, 3, 5, 9, 12], 2) == -1
    assert s.search([5], 5) == 0
    assert s.search([5], 3) == -1
    assert s.search([], 1) == -1
    assert s.search([1, 3], 1) == 0
    assert s.search([1, 3], 3) == 1
    print("all tests passed")
