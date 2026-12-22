from typing import *


class Solution:
    # Count palindromic substrings of s.
    # Idea: every palindrome is determined by its center.
    # Time: O(n^2) worst case (e.g. all same chars), Space: O(1).
    def countSubstrings(self, s: str) -> int:
        count = 0
        for i in range(len(s)):
            count += self.expand(s, i, i)      # odd length
            count += self.expand(s, i, i + 1)  # even length
        return count

    def expand(self, s: str, left: int, right: int) -> int:
        """Count palindromes growing outward from the given center."""
        found = 0
        while left >= 0 and right < len(s) and s[left] == s[right]:
            found += 1
            left -= 1
            right += 1
        return found


if __name__ == "__main__":
    sol = Solution()
    assert sol.countSubstrings("abc") == 3
    assert sol.countSubstrings("aaa") == 6
    assert sol.countSubstrings("") == 0
    assert sol.countSubstrings("a") == 1
    assert sol.countSubstrings("ab") == 2
    assert sol.countSubstrings("abba") == 6
    assert sol.countSubstrings("racecar") == 10
    print("all tests passed")
