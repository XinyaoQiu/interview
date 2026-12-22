from typing import *


class Solution:
    # Count palindromic substrings of s.
    # Idea: every palindrome is determined by its center.
    def countSubstrings(self, s: str) -> int:
        if not s:
            return 0
        # brute force: check every substring
        n = len(s)
        count = 0
        for i in range(n):
            for j in range(i, n):
                sub = s[i:j + 1]
                if sub == sub[::-1]:
                    count += 1
        return count
