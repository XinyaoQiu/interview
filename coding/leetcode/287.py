from typing import *


# Find the Duplicate Number: array of n + 1 integers in [1, n], exactly one
# value repeats. Find it without modifying the array.
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # Remember every value seen so far; the first repeat is the answer.
        seen = set()
        for x in nums:
            if x in seen:
                return x
            seen.add(x)
        return -1
