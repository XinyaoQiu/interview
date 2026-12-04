from typing import *


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    # Idea: a list is a palindrome if its values read the same
    # from the front and from the back.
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
