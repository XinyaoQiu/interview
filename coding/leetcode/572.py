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
        # KMP: fail[i] is the length of the longest proper prefix of
        # pattern[:i + 1] that is also its suffix.
        fail = [0] * len(pattern)
        k = 0
        for i in range(1, len(pattern)):
            while k and pattern[i] != pattern[k]:
                k = fail[k - 1]
            if pattern[i] == pattern[k]:
                k += 1
            fail[i] = k
        k = 0
        for ch in text:
            while k and ch != pattern[k]:
                k = fail[k - 1]
            if ch == pattern[k]:
                k += 1
            if k == len(pattern):
                return True
        return False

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
