from typing import *
from functools import lru_cache


# Count the ways to split a digit string into codes "1".."26".
# At each position, take one digit or two digits and count the rest.
class Solution:
    def numDecodings(self, s: str) -> int:
        @lru_cache(maxsize=None)
        def count(i: int) -> int:
            if i == len(s):
                return 1
            if s[i] == "0":
                return 0
            ways = count(i + 1)
            if i + 1 < len(s) and int(s[i:i + 2]) <= 26:
                ways += count(i + 2)
            return ways

        return count(0)
