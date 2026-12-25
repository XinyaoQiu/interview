from typing import *
from collections import deque


class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


# Idea: encode the tree as a preorder string with a marker ("#") for null
# children, which makes the shape unambiguous and easy to rebuild.
# Both directions use an explicit stack, so deep (skewed) trees do not hit
# Python's recursion limit.
# Time: O(n) for serialize and deserialize.
# Space: O(n) for the output string and the stack.
class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        """Encodes a tree to a single string."""
        out = []
        stack = [root]
        while stack:
            node = stack.pop()
            if node is None:
                out.append("#")
                continue
            out.append(str(node.val))
            stack.append(node.right)
            stack.append(node.left)
        return ",".join(out)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        """Decodes your encoded data to tree."""
        if not data:
            return None
        tokens = iter(data.split(","))
        first = next(tokens)
        if first == "#":
            return None
        root = TreeNode(int(first))
        # Each stack entry is (parent, side) still waiting for its child.
        stack = [(root, "right"), (root, "left")]
        for tok in tokens:
            parent, side = stack.pop()
            if tok == "#":
                continue
            child = TreeNode(int(tok))
            setattr(parent, side, child)
            stack.append((child, "right"))
            stack.append((child, "left"))
        return root


if __name__ == "__main__":
    codec = Codec()

    def build(vals):
        """Build a tree from a level-order list using None for missing nodes."""
        if not vals or vals[0] is None:
            return None
        root = TreeNode(vals[0])
        q = deque([root])
        i = 1
        while q and i < len(vals):
            node = q.popleft()
            if i < len(vals) and vals[i] is not None:
                node.left = TreeNode(vals[i])
                q.append(node.left)
            i += 1
            if i < len(vals) and vals[i] is not None:
                node.right = TreeNode(vals[i])
                q.append(node.right)
            i += 1
        return root

    def same(a, b):
        if a is None or b is None:
            return a is b
        return a.val == b.val and same(a.left, b.left) and same(a.right, b.right)

    cases = [
        [1, 2, 3, None, None, 4, 5],
        [],
        [1],
        [-1, -2, -3],
        [1, 2, None, 3, None, 4, None, 5],
        [1, None, 2, None, 3, None, 4],
        [1000, -1000, 0, 1000, None, None, -1000],
    ]
    for vals in cases:
        tree = build(vals)
        assert same(codec.deserialize(codec.serialize(tree)), tree), vals
    assert codec.serialize(build([1, 2, 3, None, None, 4, 5])) == "1,2,#,#,3,4,#,#,5,#,#"
    assert codec.serialize(None) == "#"
    assert codec.deserialize("") is None
    # Deeply skewed tree: must not hit the recursion limit.
    root = TreeNode(0)
    cur = root
    for v in range(1, 5000):
        cur.left = TreeNode(v)
        cur = cur.left
    assert codec.deserialize(codec.serialize(root)).val == 0
    data = codec.serialize(root)
    assert data.count("#") == 5001
    print("all tests passed")
