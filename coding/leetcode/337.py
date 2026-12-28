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
        # dfs returns (best if this node is robbed, best if it is skipped)
        def dfs(node: Optional[TreeNode]) -> Tuple[int, int]:
            if not node:
                return 0, 0
            left_rob, left_skip = dfs(node.left)
            right_rob, right_skip = dfs(node.right)
            rob_this = node.val + left_skip + right_skip
            skip_this = max(left_rob, left_skip) + max(right_rob, right_skip)
            return rob_this, skip_this

        return max(dfs(root))
