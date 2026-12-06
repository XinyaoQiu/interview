from typing import *


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    # Idea: two lists share a common tail; find the first shared node.
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        if not headA or not headB:
            return None
        seen = set()
        node = headA
        while node:
            seen.add(node)
            node = node.next
        node = headB
        while node:
            if node in seen:
                return node
            node = node.next
        return None
