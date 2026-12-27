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


if __name__ == "__main__":
    s = Solution()
    def norm(x):
        return sorted(sorted(q) for q in x)
    assert norm(s.fourSum([1, 0, -1, 0, -2, 2], 0)) == norm([[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]])
    assert s.fourSum([2, 2, 2, 2, 2], 8) == [[2, 2, 2, 2]]
    assert s.fourSum([1, 2, 3], 6) == []
    assert s.fourSum([0, 0, 0, 0], 1) == []
    assert s.fourSum([-3, -1, 0, 2, 4, 5], 2) == [[-3, -1, 2, 4]]
    assert s.fourSum([1000000000] * 4, -294967296) == []
    print("all tests passed")
