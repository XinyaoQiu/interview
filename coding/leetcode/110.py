from typing import *


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# A tree is height-balanced if, at every node, the heights of the
# left and right subtrees differ by at most 1.
class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        # Returns the subtree height, or -1 if the subtree is unbalanced.
        def height(node: Optional[TreeNode]) -> int:
            if not node:
                return 0
            left = height(node.left)
            if left == -1:
                return -1
            right = height(node.right)
            if right == -1 or abs(left - right) > 1:
                return -1
            return 1 + max(left, right)

        return height(root) != -1
