from typing import *


# Count the ways to split a digit string into codes "1".."26".
# At each position, take one digit or two digits and count the rest.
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
