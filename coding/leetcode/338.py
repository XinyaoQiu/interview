from typing import *

# Idea: for every i in [0, n], count the number of 1 bits in its binary form.

class Solution:
    def countBits(self, n: int) -> List[int]:
        if n < 0:
            return []
        res = []
        for i in range(n + 1):
            count = 0
            x = i
            while x:
                count += x & 1
                x >>= 1
            res.append(count)
        return res
