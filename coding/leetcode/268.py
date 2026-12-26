from typing import *

# Missing Number: nums holds n distinct numbers from [0, n]; find the missing one.
# Idea: the sum 0..n is known, so the missing number is expected sum minus actual sum.


class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        return n * (n + 1) // 2 - sum(nums)


# Time: O(n) for one pass to sum the array. Space: O(1).

if __name__ == "__main__":
    s = Solution()
    assert s.missingNumber([3, 0, 1]) == 2
    assert s.missingNumber([0, 1]) == 2
    assert s.missingNumber([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    assert s.missingNumber([0]) == 1
    assert s.missingNumber([1]) == 0
    print("all tests passed")
