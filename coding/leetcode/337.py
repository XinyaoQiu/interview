from typing import *


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# Idea: a node is either robbed (then its children are skipped) or skipped
# (then its children are free to be robbed or not).
# Time: O(n), each node is visited once.
# Space: O(h) recursion stack, h = tree height.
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


def build(vals):
    nodes = [None if v is None else TreeNode(v) for v in vals]
    kids = nodes[::-1]
    root = kids.pop()
    for n in nodes:
        if n:
            if kids:
                n.left = kids.pop()
            if kids:
                n.right = kids.pop()
    return root


if __name__ == "__main__":
    s = Solution()
    assert s.rob(build([3, 2, 3, None, 3, None, 1])) == 7
    assert s.rob(build([3, 4, 5, 1, 3, None, 1])) == 9
    assert s.rob(None) == 0
    assert s.rob(TreeNode(5)) == 5
    assert s.rob(build([2, 1, 3, None, 4])) == 7
    print("all tests passed")
