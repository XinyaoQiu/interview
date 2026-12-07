from typing import *

# Reverse the digits of a signed 32-bit integer.
# Return 0 if the reversed value does not fit in 32 bits.


class Solution:
    def reverse(self, x: int) -> int:
        # first working version: reverse the string form of the number
        sign = -1 if x < 0 else 1
        s = str(abs(x))
        res = sign * int(s[::-1])
        # handle 32-bit overflow
        if res < -(2 ** 31) or res > 2 ** 31 - 1:
            return 0
        return res
