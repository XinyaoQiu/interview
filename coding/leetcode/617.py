from typing import *


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    # Time: O(min(n, m)) nodes visited. Space: O(min(h1, h2)) recursion stack.
    # Idea: walk both trees together; overlapping nodes get their values summed.
    def mergeTrees(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> Optional[TreeNode]:
        # If one side is empty, the other subtree can be reused as is.
        if root1 is None:
            return root2
        if root2 is None:
            return root1
        root1.val += root2.val
        root1.left = self.mergeTrees(root1.left, root2.left)
        root1.right = self.mergeTrees(root1.right, root2.right)
        return root1


def build(vals):
    if not vals or vals[0] is None:
        return None
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    kids = nodes[1:]
    i = 0
    for n in nodes:
        if n is None:
            continue
        if i < len(kids):
            n.left = kids[i]
            i += 1
        if i < len(kids):
            n.right = kids[i]
            i += 1
    return nodes[0]


def dump(root):
    out, q = [], [root]
    while q:
        n = q.pop(0)
        if n is None:
            out.append(None)
        else:
            out.append(n.val)
            q += [n.left, n.right]
    while out and out[-1] is None:
        out.pop()
    return out


if __name__ == "__main__":
    s = Solution()
    cases = [
        ([1, 3, 2, 5], [2, 1, 3, None, 4, None, 7], [3, 4, 5, 5, 4, None, 7]),
        ([1], [1, 2], [2, 2]),
        ([], [1], [1]),
        ([], [], []),
    ]
    for a, b, want in cases:
        got = dump(s.mergeTrees(build(a), build(b)))
        assert got == want, (a, b, got, want)
    print("all tests passed")
