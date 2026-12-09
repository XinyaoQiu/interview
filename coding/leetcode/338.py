from typing import *

# Idea: bits(i) = bits(i >> 1) + (i & 1), reuse the answer already computed
# for i >> 1 instead of recounting every bit.

class Solution:
    def countBits(self, n: int) -> List[int]:
        if n < 0:
            return []
        res = [0] * (n + 1)
        for i in range(1, n + 1):
            res[i] = res[i >> 1] + (i & 1)
        return res
