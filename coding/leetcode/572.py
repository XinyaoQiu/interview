from typing import *


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # Return True if some node of root starts a tree identical to subRoot,
    # matching both structure and values all the way down to the leaves.
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        # An empty tree is a subtree of any tree, including an empty one.
        if not subRoot:
            return True
        if not root:
            return False
        if self.isSameTree(root, subRoot):
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def isSameTree(self, a: Optional[TreeNode], b: Optional[TreeNode]) -> bool:
        if not a or not b:
            return a is b
        return (a.val == b.val
                and self.isSameTree(a.left, b.left)
                and self.isSameTree(a.right, b.right))
