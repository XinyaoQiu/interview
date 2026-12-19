from typing import *


# Find the Duplicate Number: array of n + 1 integers in [1, n], exactly one
# value repeats. Find it without modifying the array.
# Time: O(n), Space: O(1), and the input array is not modified.
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # Treat i -> nums[i] as a linked list. Values are in [1, n], so index 0
        # is never pointed to, and the duplicate is where the cycle starts.
        # Phase 1: tortoise moves 1 step, hare moves 2 steps until they meet
        # inside the cycle.
        slow = nums[0]
        fast = nums[0]
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        # Phase 2: restart one pointer from the head; moving both 1 step at a
        # time, they meet at the cycle entrance, which is the duplicate.
        slow = nums[0]
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]
        duplicate = slow
        return duplicate


if __name__ == "__main__":
    sol = Solution()
    assert sol.findDuplicate([1, 3, 4, 2, 2]) == 2
    assert sol.findDuplicate([3, 1, 3, 4, 2]) == 3
    assert sol.findDuplicate([3, 3, 3, 3, 3]) == 3
    print("all tests passed")
    # Smallest input and duplicates at the ends of the value range.
    assert sol.findDuplicate([1, 1]) == 1
    assert sol.findDuplicate([1, 1, 2]) == 1
    assert sol.findDuplicate([2, 2, 2, 2, 2]) == 2

    # Compare with the hash set approach on random inputs.
    import random

    for _ in range(500):
        n = random.randint(1, 30)
        dup = random.randint(1, n)
        arr = list(range(1, n + 1)) + [dup]
        random.shuffle(arr)
        assert sol.findDuplicate(arr) == dup
    print("edge and random tests passed")
