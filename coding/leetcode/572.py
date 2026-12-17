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
