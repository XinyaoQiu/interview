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
        return self.serialize(subRoot) in self.serialize(root)

    def serialize(self, node: Optional[TreeNode]) -> str:
        # Preorder with null markers. The leading comma on each value stops
        # a value such as 2 from matching the tail of 12.
        if not node:
            return ",#"
        return f",{node.val}" + self.serialize(node.left) + self.serialize(node.right)
