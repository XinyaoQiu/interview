from typing import *

# Problem: given n, return an array where ans[i] is the number of 1s in the
# binary representation of i for 0 <= i <= n.
#
# Idea: bits(i) = bits(i >> 1) + (i & 1), reuse the answer already computed
# for i >> 1 instead of recounting every bit.

# Time: O(n), each value is computed in O(1) from a smaller one.
# Space: O(n) for the output array (no extra space besides it).

class Solution:
    def countBits(self, n: int) -> List[int]:
        if n < 0:
            return []
        bits = [0] * (n + 1)
        for i in range(1, n + 1):
            bits[i] = bits[i >> 1] + (i & 1)
        return bits


if __name__ == "__main__":
    sol = Solution()
    assert sol.countBits(2) == [0, 1, 1]
    assert sol.countBits(5) == [0, 1, 1, 2, 1, 2]
    assert sol.countBits(0) == [0]
    assert sol.countBits(1) == [0, 1]
    assert sol.countBits(-1) == []
    n = 1000
    expected = [bin(i).count("1") for i in range(n + 1)]
    assert sol.countBits(n) == expected
    print("all tests passed")
