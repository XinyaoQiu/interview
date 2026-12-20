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


if __name__ == "__main__":
    sol = Solution()
    assert sol.decodeString("3[a]2[bc]") == "aaabcbc"
    assert sol.decodeString("3[a2[c]]") == "accaccacc"
    assert sol.decodeString("2[abc]3[cd]ef") == "abcabccdcdcdef"
    assert sol.decodeString("") == ""
    assert sol.decodeString("abc") == "abc"
    assert sol.decodeString("10[a]") == "a" * 10
    assert sol.decodeString("2[2[2[a]]]") == "a" * 8
    assert sol.decodeString("1[]x") == "x"
    print("all tests passed")
