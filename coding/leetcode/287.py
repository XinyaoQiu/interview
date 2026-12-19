from typing import *


# Find the Duplicate Number: array of n + 1 integers in [1, n], exactly one
# value repeats. Find it without modifying the array.
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # Treat i -> nums[i] as a linked list. Values are in [1, n], so index 0
        # is never pointed to, and the duplicate is where the cycle starts.
        slow = fast = nums[0]
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        return slow
