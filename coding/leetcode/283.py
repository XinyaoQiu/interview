from typing import *


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        Idea: move all zeroes to the end while keeping the order of non-zero elements.
        Each non-zero value is swapped forward at most once, so relative order is stable.

        Time: O(n), single pass.
        Space: O(1), swaps are done in-place.
        """
        if len(nums) <= 1:
            return
        # Invariant: nums[:insert_pos] holds the non-zero values seen so far, in order.
        insert_pos = 0
        for scan in range(len(nums)):
            if nums[scan] != 0:
                nums[insert_pos], nums[scan] = nums[scan], nums[insert_pos]
                insert_pos += 1


if __name__ == "__main__":
    s = Solution()
    a = [0, 1, 0, 3, 12]
    s.moveZeroes(a)
    assert a == [1, 3, 12, 0, 0], a
    b = [0]
    s.moveZeroes(b)
    assert b == [0], b
    cases = [
        ([], []),
        ([5], [5]),
        ([0, 0, 0], [0, 0, 0]),
        ([1, 2, 3], [1, 2, 3]),
        ([0, 0, 1], [1, 0, 0]),
        ([1, 0, 0], [1, 0, 0]),
        ([-1, 0, -2, 0, 3], [-1, -2, 3, 0, 0]),
    ]
    for nums, expected in cases:
        s.moveZeroes(nums)
        assert nums == expected, (nums, expected)

    # Randomized check against a simple reference implementation.
    import random

    for _ in range(500):
        nums = [random.choice([0, 0, 1, -2, 7]) for _ in range(random.randint(0, 12))]
        expected = [x for x in nums if x != 0] + [0] * nums.count(0)
        s.moveZeroes(nums)
        assert nums == expected, (nums, expected)
    print("all tests passed")
