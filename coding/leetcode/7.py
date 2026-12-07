from typing import *

# Reverse the digits of a signed 32-bit integer.
# Return 0 if the reversed value does not fit in 32 bits.
#
# Approach: repeatedly take the last digit of |x| and append it to the result.
# Apply the sign at the end and check the 32-bit range.
# Time:  O(log10 |x|), one step per digit.
# Space: O(1).


class Solution:
    def reverse(self, x: int) -> int:
        # pop digits off x and push them onto res, no string conversion
        INT_MAX = 2 ** 31 - 1
        INT_MIN = -(2 ** 31)
        sign = -1 if x < 0 else 1
        x = abs(x)
        res = 0
        while x:
            x, digit = divmod(x, 10)
            res = res * 10 + digit
        res *= sign
        if res < INT_MIN or res > INT_MAX:
            return 0
        return res
