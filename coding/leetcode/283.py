from typing import *


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        Idea: move all zeroes to the end while keeping the order of non-zero elements.
        """
        if len(nums) <= 1:
            return
        non_zero = [x for x in nums if x != 0]
        zeros = [0] * (len(nums) - len(non_zero))
        nums[:] = non_zero + zeros
