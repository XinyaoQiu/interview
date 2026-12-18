from typing import *


class Solution:
    # Idea: values are in 1..n, so use the array itself as a presence marker.
    # For each value v, flip the sign of nums[v - 1]. Indexes that stay
    # positive correspond to numbers that never appeared.
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        for v in nums:
            idx = abs(v) - 1
            if nums[idx] > 0:
                nums[idx] = -nums[idx]
        return [i + 1 for i, v in enumerate(nums) if v > 0]

    # Time: O(n) - one pass to mark, one pass to collect.
    # Space: O(1) extra (output list excluded); input is modified in place.


if __name__ == "__main__":
    s = Solution()
    cases = [
        ([4, 3, 2, 7, 8, 2, 3, 1], [5, 6]),
        ([1, 1], [2]),
        ([1], []),
        ([2, 2], [1]),
        ([1, 2, 3, 4], []),
        ([5, 5, 5, 5, 5], [1, 2, 3, 4]),
    ]
    for nums, expected in cases:
        got = s.findDisappearedNumbers(list(nums))
        assert got == expected, (nums, got, expected)
    print("all tests passed")
