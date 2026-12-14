from typing import *

class Solution:
    # A window can become one repeated letter if the number of characters
    # other than its most frequent letter is at most k.
    def characterReplacement(self, s: str, k: int) -> int:
        # max_freq is never decreased when the window moves. A stale value
        # cannot produce a longer answer, because the window only grows
        # when some letter reaches a new highest frequency.
        # The window never shrinks, so its final size is the best size.
        # Time: O(n), space: O(1) (at most 26 uppercase letters).
        count = {}
        left = 0
        max_freq = 0
        for right, ch in enumerate(s):
            count[ch] = count.get(ch, 0) + 1
            max_freq = max(max_freq, count[ch])
            if right - left + 1 - max_freq > k:
                count[s[left]] -= 1
                left += 1
        return len(s) - left


if __name__ == "__main__":
    solution = Solution()
    cases = [
        ("ABAB", 2, 4),
        ("AABABBA", 1, 4),
        ("A", 0, 1),
        ("AAAA", 0, 4),
        ("ABCDE", 0, 1),
        ("ABCDE", 1, 2),
        ("ABBB", 2, 4),
        ("AAABBC", 0, 3),
        ("ABC", 3, 3),
    ]
    for s, k, expected in cases:
        result = solution.characterReplacement(s, k)
        assert result == expected, (s, k, result, expected)
    print("all tests passed")
