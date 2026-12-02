from typing import *


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # Idea: the right side view is the last node of every level.
    # Time O(n): every node is visited once.
    # Space O(w): w is the maximum width of the tree (size of one level).
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        view = []
        level = [root]
        while level:
            view.append(level[-1].val)
            level = [child for node in level for child in (node.left, node.right) if child]
        return view


def build(vals):
    # Build a tree from a level-order list using None for missing nodes.
    if not vals:
        return None
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    kids = iter(nodes[1:])
    for n in nodes:
        if n:
            n.left = next(kids, None)
            n.right = next(kids, None)
    return nodes[0]


if __name__ == "__main__":
    s = Solution()
    assert s.rightSideView(build([1, 2, 3, None, 5, None, 4])) == [1, 3, 4]
    assert s.rightSideView(build([1, 2, 3, 4, None, None, None, 5])) == [1, 3, 4, 5]
    assert s.rightSideView(build([1, None, 3])) == [1, 3]
    assert s.rightSideView(build([1, 2])) == [1, 2]
    assert s.rightSideView(build([7])) == [7]
    assert s.rightSideView(build([])) == []
    print("all tests passed")
