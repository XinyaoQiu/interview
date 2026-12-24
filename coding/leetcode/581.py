from typing import *


class Solution:
    # Time O(n), space O(1). Already sorted input gives right = -1, left = 0 -> 0.
    # Idea: scan left to right tracking the running max; any element below it
    # must be inside the range (right end). Scan right to left tracking the
    # running min; any element above it is inside the range (left end).
    def findUnsortedSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        left, right = 0, -1
        high, low = float("-inf"), float("inf")
        for i in range(n):
            if nums[i] < high:
                right = i
            else:
                high = nums[i]
            j = n - 1 - i
            if nums[j] > low:
                left = j
            else:
                low = nums[j]
        return right - left + 1


if __name__ == "__main__":
    s = Solution()
    cases = [
        ([2, 6, 4, 8, 10, 9, 15], 5),
        ([1, 2, 3, 4], 0),
        ([1], 0),
        ([2, 1], 2),
        ([1, 1, 1, 1], 0),
        ([1, 3, 2, 2, 2], 4),
        ([1, 2, 4, 5, 3], 3),
        ([5, 4, 3, 2, 1], 5),
    ]
    for nums, want in cases:
        got = s.findUnsortedSubarray(nums)
        assert got == want, (nums, got, want)
    import random
    for _ in range(2000):
        a = [random.randint(0, 6) for _ in range(random.randint(1, 10))]
        b = sorted(a)
        idx = [i for i in range(len(a)) if a[i] != b[i]]
        want = idx[-1] - idx[0] + 1 if idx else 0
        assert s.findUnsortedSubarray(a) == want, a
    print("all tests passed")
