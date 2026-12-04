from typing import *


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    # Idea: a list is a palindrome if its values read the same
    # from the front and from the back.
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        values = []
        node = head
        while node:
            values.append(node.val)
            node = node.next
        return values == values[::-1]
