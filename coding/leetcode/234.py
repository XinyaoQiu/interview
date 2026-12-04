from typing import *


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    # Idea: a list is a palindrome if its values read the same
    # from the front and from the back.
    #
    # Approach: find the middle with slow/fast pointers, reverse the
    # second half, compare it with the first half, then reverse it back.
    # For odd lengths the middle node belongs to the second half and
    # ends up being compared with itself.
    #
    # Time: O(n)
    # Space: O(1)
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        middle = self._findMiddle(head)
        tail = self._reverse(middle)
        result = self._matches(head, tail)
        self._reverse(tail)
        return result

    def _findMiddle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def _reverse(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        while head:
            nxt = head.next
            head.next = prev
            prev = head
            head = nxt
        return prev

    def _matches(self, left: Optional[ListNode], right: Optional[ListNode]) -> bool:
        while right:
            if left.val != right.val:
                return False
            left = left.next
            right = right.next
        return True


def build(values: List[int]) -> Optional[ListNode]:
    dummy = ListNode()
    node = dummy
    for value in values:
        node.next = ListNode(value)
        node = node.next
    return dummy.next


if __name__ == "__main__":
    solution = Solution()
    assert solution.isPalindrome(build([1, 2, 2, 1])) is True
    assert solution.isPalindrome(build([1, 2])) is False
    assert solution.isPalindrome(build([7])) is True
    assert solution.isPalindrome(build([1, 2, 1])) is True
    assert solution.isPalindrome(build([1, 2, 3])) is False
    assert solution.isPalindrome(build([1, 2, 3, 1])) is False

    # the input list must be left unchanged
    for values in ([1, 2, 3, 2, 1], [1, 2, 3, 4]):
        head = build(values)
        solution.isPalindrome(head)
        seen = []
        while head:
            seen.append(head.val)
            head = head.next
        assert seen == values

    print("all tests passed")
