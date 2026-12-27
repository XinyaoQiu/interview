from typing import *


class Solution:
    # Sort the array, fix two numbers, then find the other two with two pointers.
    # Skip duplicates at every level so each quadruplet appears once.
    # Time: O(n^3), Space: O(1) extra (ignoring the output and sorting).
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        n = len(nums)
        if n < 4:
            return []
        nums.sort()
        res = []
        for i in range(n):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            # smallest possible sum already too big, or largest too small
            if nums[i] * 4 > target:
                break
            if nums[i] + nums[n - 3] + nums[n - 2] + nums[n - 1] < target:
                continue
            for j in range(i + 1, n):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                lo, hi = j + 1, n - 1
                while lo < hi:
                    s = nums[i] + nums[j] + nums[lo] + nums[hi]
                    if s == target:
                        res.append([nums[i], nums[j], nums[lo], nums[hi]])
                        lo += 1
                        hi -= 1
                        while lo < hi and nums[lo] == nums[lo - 1]:
                            lo += 1
                    elif s < target:
                        lo += 1
                    else:
                        hi -= 1
        return res
