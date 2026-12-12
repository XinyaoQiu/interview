from typing import *


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# A tree is height-balanced if, at every node, the heights of the
# left and right subtrees differ by at most 1.
#
# Post-order DFS: each node is visited once and passes its height up,
# stopping early once any subtree is found to be unbalanced.
# Time: O(n). Space: O(h) for the recursion stack, h = tree height.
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


if __name__ == "__main__":
    solution = Solution()

    balanced = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert solution.isBalanced(balanced) is True

    deep_left = TreeNode(3, TreeNode(3, TreeNode(4), TreeNode(4)), TreeNode(2))
    unbalanced = TreeNode(1, deep_left, TreeNode(2))
    assert solution.isBalanced(unbalanced) is False

    assert solution.isBalanced(None) is True
    assert solution.isBalanced(TreeNode(1)) is True
    assert solution.isBalanced(TreeNode(1, None, TreeNode(2))) is True
    assert solution.isBalanced(TreeNode(1, None, TreeNode(2, None, TreeNode(3)))) is False

    # Balanced at the root but not further down.
    hidden = TreeNode(1, TreeNode(2, TreeNode(3, TreeNode(4))),
                      TreeNode(2, None, TreeNode(3, None, TreeNode(4))))
    assert solution.isBalanced(hidden) is False

    print("all tests passed")
