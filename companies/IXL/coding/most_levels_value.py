# from collections import deque


# class TreeNode:
#     def __init__(self, val, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


# def most_levels_value(root):
#     if not root:
#         return []
#     level_count = {}
#     q = deque([root])
#     while q:
#         seen = {}
#         for _ in range(len(q)):
#             node = q.popleft()
#             seen[node.val] = None
#             if node.left:
#                 q.append(node.left)
#             if node.right:
#                 q.append(node.right)
#         for val in seen:
#             level_count[val] = level_count.get(val, 0) + 1
#     best = max(level_count.values())
#     return [val for val, cnt in level_count.items() if cnt == best]

from collections import defaultdict, deque

class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def most_levels_value(root):
    if not root:
        return 
    level_count = defaultdict(int)
    q = deque([root])
    while q:
        seen = set()
        for _ in range(len(q)):
            node = q.popleft()
            seen.add(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        for val in seen:
            level_count[val] += 1
    return max(level_count, key=level_count.get)
