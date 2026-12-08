from typing import *


# Count the ways to split a digit string into codes "1".."26".
# At each position, take one digit or two digits and count the rest.
#
# dp[i] = dp[i + 1] (single digit) + dp[i + 2] (two digits, if <= 26),
# and dp[i] = 0 when s[i] is "0". Only the last two values are needed.
# Time: O(n), Space: O(1).
class Solution:
    def numDecodings(self, s: str) -> int:
        # Ways to decode the suffixes starting at i + 1 and i + 2.
        next_one, next_two = 1, 0

        for i in range(len(s) - 1, -1, -1):
            ways = 0
            if s[i] != "0":
                ways = next_one
                if i + 1 < len(s) and int(s[i:i + 2]) <= 26:
                    ways += next_two
            next_one, next_two = ways, next_one

        return next_one


if __name__ == "__main__":
    solution = Solution()
    cases = [
        ("12", 2),
        ("226", 3),
        ("06", 0),
        ("0", 0),
        ("10", 1),
        ("27", 1),
        ("100", 0),
        ("2101", 1),
        ("11106", 2),
    ]
    for s, expected in cases:
        result = solution.numDecodings(s)
        assert result == expected, (s, result, expected)
    print("all tests passed")
