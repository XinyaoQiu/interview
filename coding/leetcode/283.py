from typing import *


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        Idea: move all zeroes to the end while keeping the order of non-zero elements.

        Time: O(n), single pass.
        Space: O(1), swaps are done in-place.
        """
        if len(nums) <= 1:
            return
        # Two pointers: i scans, j is the next slot for a non-zero value.
        j = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[j], nums[i] = nums[i], nums[j]
                j += 1
