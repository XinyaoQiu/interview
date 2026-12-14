from typing import *

class Solution:
    # A window can become one repeated letter if the number of characters
    # other than its most frequent letter is at most k.
    def characterReplacement(self, s: str, k: int) -> int:
        best = 0
        for left in range(len(s)):
            count = {}
            max_freq = 0
            for right in range(left, len(s)):
                count[s[right]] = count.get(s[right], 0) + 1
                max_freq = max(max_freq, count[s[right]])
                if right - left + 1 - max_freq <= k:
                    best = max(best, right - left + 1)
        return best
