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
        pass
