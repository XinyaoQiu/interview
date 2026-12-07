from typing import *

# Reverse the digits of a signed 32-bit integer.
# Return 0 if the reversed value does not fit in 32 bits.
#
# Approach: repeatedly take the last digit of |x| and append it to the result.
# Apply the sign at the end and check the 32-bit range.
# Time:  O(log10 |x|), one step per digit.
# Space: O(1).

INT_MAX = 2 ** 31 - 1
INT_MIN = -(2 ** 31)


class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        rest = abs(x)
        reversed_value = 0
        while rest:
            rest, digit = divmod(rest, 10)
            reversed_value = reversed_value * 10 + digit
        reversed_value *= sign
        if reversed_value < INT_MIN or reversed_value > INT_MAX:
            return 0
        return reversed_value


if __name__ == "__main__":
    s = Solution()
    tests = [
        (123, 321),
        (-123, -321),
        (120, 21),
        (0, 0),
        (5, 5),
        (-10, -1),
        (1534236469, 0),
        (-2147483648, 0),
        (2147483647, 0),
        (1463847412, 2147483641),
        (-1463847412, -2147483641),
    ]
    for given, expected in tests:
        got = s.reverse(given)
        assert got == expected, (given, got, expected)
    print("all tests passed")
