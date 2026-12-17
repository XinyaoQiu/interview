from typing import *


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # Approach: a preorder serialization that records null children describes
    # a tree uniquely, and every subtree is one contiguous block of it. So
    # subRoot is a subtree of root exactly when its string occurs in root's.
    # Time O(m + n), space O(m + n), for m nodes in root and n in subRoot
    # (values have bounded length).
    #
    # Return True if some node of root starts a tree identical to subRoot,
    # matching both structure and values all the way down to the leaves.
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # An empty tree is a subtree of any tree, including an empty one.
        if not subRoot:
            return True
        return self.contains(self.serialize(root), self.serialize(subRoot))

    def contains(self, text: str, pattern: str) -> bool:
        # KMP string search.
        fail = self.prefixFunction(pattern)
        matched = 0
        for ch in text:
            while matched and ch != pattern[matched]:
                matched = fail[matched - 1]
            if ch == pattern[matched]:
                matched += 1
            if matched == len(pattern):
                return True
        return False

    def prefixFunction(self, pattern: str) -> List[int]:
        # fail[i] is the length of the longest proper prefix of
        # pattern[:i + 1] that is also its suffix.
        fail = [0] * len(pattern)
        length = 0
        for i in range(1, len(pattern)):
            while length and pattern[i] != pattern[length]:
                length = fail[length - 1]
            if pattern[i] == pattern[length]:
                length += 1
            fail[i] = length
        return fail

    def serialize(self, root: Optional[TreeNode]) -> str:
        # Preorder with null markers. The leading comma on each value stops
        # a value such as 2 from matching the tail of 12.
        # An explicit stack avoids hitting the recursion limit on deep trees.
        parts = []
        stack = [root]
        while stack:
            node = stack.pop()
            if not node:
                parts.append(",#")
                continue
            parts.append(f",{node.val}")
            stack.append(node.right)
            stack.append(node.left)
        return "".join(parts)


def build(values: List[Optional[int]]) -> Optional[TreeNode]:
    # Level-order list in LeetCode format, None marks a missing child.
    if not values:
        return None
    nodes = [None if v is None else TreeNode(v) for v in values]
    children = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(children, None)
            node.right = next(children, None)
    return nodes[0]


if __name__ == "__main__":
    solution = Solution()
    assert solution.isSubtree(build([3, 4, 5, 1, 2]), build([4, 1, 2]))
    assert not solution.isSubtree(
        build([3, 4, 5, 1, 2, None, None, None, None, 0]), build([4, 1, 2]))
    # Values that share digits must not match each other.
    assert not solution.isSubtree(build([12]), build([2]))
    # Negative values.
    assert solution.isSubtree(build([1, -2, 3]), build([-2]))
    assert not solution.isSubtree(build([-2]), build([2]))
    # Same values but different shape.
    assert not solution.isSubtree(build([1, 2]), build([1, None, 2]))
    # Whole tree, and empty inputs.
    assert solution.isSubtree(build([1, 2, 3]), build([1, 2, 3]))
    assert solution.isSubtree(build([1]), build([]))
    assert not solution.isSubtree(build([]), build([1]))
    # Deep chain that would overflow a recursive traversal.
    chain = None
    for _ in range(5000):
        chain = TreeNode(1, chain)
    assert solution.isSubtree(chain, TreeNode(1, TreeNode(1)))
    print("all tests passed")
