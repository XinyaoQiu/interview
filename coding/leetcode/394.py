from typing import *


class Solution:
    # Idea: use a stack to remember the string built so far and the repeat
    # count whenever we enter a '[' and restore them on the matching ']'.
    # Time: O(L) where L is the length of the decoded string.
    # Space: O(n) for the stack plus the output string.
    def decodeString(self, s: str) -> str:
        if not s:
            return ""
        stack: List[Tuple[str, int]] = []
        current = ""
        num = 0
        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)
            elif ch == "[":
                stack.append((current, num))
                current = ""
                num = 0
            elif ch == "]":
                prev_str, repeat = stack.pop()
                current = prev_str + current * repeat
            else:
                current += ch
        return current
