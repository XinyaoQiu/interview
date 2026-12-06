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


if __name__ == "__main__":
    def build(vals, tail=None):
        head = tail
        for v in reversed(vals):
            n = ListNode(v)
            n.next = head
            head = n
        return head

    s = Solution()
    common = build([8, 4, 5])
    a = build([4, 1], common)
    b = build([5, 6, 1], common)
    assert s.getIntersectionNode(a, b) is common

    common = build([2, 4])
    assert s.getIntersectionNode(build([1, 9, 1], common), build([3], common)) is common

    assert s.getIntersectionNode(build([2, 6, 4]), build([1, 5])) is None
    assert s.getIntersectionNode(None, build([1])) is None
    assert s.getIntersectionNode(None, None) is None
    n = build([1])
    assert s.getIntersectionNode(n, n) is n
    print("all tests passed")
