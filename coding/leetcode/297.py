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
