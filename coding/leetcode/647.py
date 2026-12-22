from typing import *


class Solution:
    # Count palindromic substrings of s.
    # Idea: every palindrome is determined by its center.
    # Time: O(n^2) worst case (e.g. all same chars), Space: O(1).
    def countSubstrings(self, s: str) -> int:
        if not s:
            return 0
        n = len(s)
        count = 0
        # 2n - 1 centers: n single characters and n - 1 gaps between characters
        for center in range(2 * n - 1):
            left = center // 2
            right = left + center % 2
            while left >= 0 and right < n and s[left] == s[right]:
                count += 1
                left -= 1
                right += 1
        return count
