from typing import *


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    # Idea: two lists share a common tail; find the first shared node.
    # Two pointers walk A then B / B then A, so both travel lenA + lenB
    # steps and meet at the intersection (or at None if there is none).
    # Time: O(m + n), Space: O(1).
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        if not headA or not headB:
            return None
        a, b = headA, headB
        while a is not b:
            a = a.next if a else headB
            b = b.next if b else headA
        return a
