from typing import *


class Solution:
    # Idea: every letter must live in exactly one part, so a part must
    # extend at least to the last occurrence of each letter inside it.
    # Time: O(n) - one pass to record last indexes, one pass to cut parts.
    # Space: O(1) - the map holds at most 26 lowercase letters.
    def partitionLabels(self, s: str) -> List[int]:
        last = {c: i for i, c in enumerate(s)}
        res = []
        start = end = 0
        for i, c in enumerate(s):
            end = max(end, last[c])
            if i == end:
                res.append(end - start + 1)
                start = i + 1
        return res


if __name__ == "__main__":
    sol = Solution()
    assert sol.partitionLabels("ababcbacadefegdehijhklij") == [9, 7, 8]
    assert sol.partitionLabels("eccbbbbdec") == [10]
    assert sol.partitionLabels("a") == [1]
    assert sol.partitionLabels("abc") == [1, 1, 1]
    assert sol.partitionLabels("aaaa") == [4]
    print("all tests passed")
