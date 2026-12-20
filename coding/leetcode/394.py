from typing import *


class Solution:
    # Idea: use a stack to remember the string built so far and the repeat
    # count whenever we enter a '[' and restore them on the matching ']'.
    # Time: O(n * max output factor) - bounded by the length of the decoded
    # string, since each character is copied once per enclosing repeat.
    # Space: O(n) for the stack plus the output string.
    def decodeString(self, s: str) -> str:
        if not s:
            return ""
        stack = []
        cur = ""
        k = 0
        for ch in s:
            if ch.isdigit():
                k = k * 10 + int(ch)
            elif ch == "[":
                stack.append((cur, k))
                cur = ""
                k = 0
            elif ch == "]":
                prev, times = stack.pop()
                cur = prev + cur * times
            else:
                cur += ch
        return cur
