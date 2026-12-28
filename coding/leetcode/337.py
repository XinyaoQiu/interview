from typing import *


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# Idea: a node is either robbed (then its children are skipped) or skipped
# (then its children are free to be robbed or not).
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        # Option 1: rob this node, then skip its children and take grandchildren.
        robbed = root.val
        if root.left:
            robbed += self.rob(root.left.left) + self.rob(root.left.right)
        if root.right:
            robbed += self.rob(root.right.left) + self.rob(root.right.right)
        # Option 2: skip this node and solve both subtrees independently.
        skipped = self.rob(root.left) + self.rob(root.right)
        return max(robbed, skipped)
