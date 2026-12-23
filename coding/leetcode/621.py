from typing import *
import heapq
import random
from collections import Counter, deque


class Solution:
    # Idea: the same task must be separated by at least n slots,
    # so the most frequent tasks decide how many idle slots we need.
    # Heap simulation. Time: O(T * log 26), Space: O(1).
    def leastIntervalHeap(self, tasks: List[str], n: int) -> int:
        if not tasks:
            return 0
        if n == 0:
            return len(tasks)
        # simulate time with a max heap of remaining counts
        heap = [-c for c in Counter(tasks).values()]
        heapq.heapify(heap)
        cooldown = deque()  # (ready_time, remaining_count)
        time = 0
        while heap or cooldown:
            time += 1
            if heap:
                cnt = 1 + heapq.heappop(heap)
                if cnt:
                    cooldown.append((time + n, cnt))
            if cooldown and cooldown[0][0] == time:
                heapq.heappush(heap, cooldown.popleft()[1])
        return time

    # Approach: lay out the most frequent task in (max_freq - 1) full frames
    # of size n + 1, then append the final partial frame holding every task
    # that ties for the max count. If other tasks fill all idle slots, the
    # answer is just len(tasks).
    # Time: O(T) to count, Space: O(1) since there are at most 26 task types.
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        max_freq = max(counts.values(), default=0)
        num_max_freq = sum(1 for c in counts.values() if c == max_freq)
        return max(len(tasks), (max_freq - 1) * (n + 1) + num_max_freq)


if __name__ == "__main__":
    s = Solution()
    assert s.leastInterval(["A", "A", "A", "B", "B", "B"], 2) == 8
    assert s.leastInterval(["A", "C", "A", "B", "D", "B"], 1) == 6
    assert s.leastInterval(["A", "A", "A", "B", "B", "B"], 3) == 10
    assert s.leastInterval(["A"], 5) == 1
    assert s.leastInterval(["A", "A", "A", "B", "B", "B"], 0) == 6
    assert s.leastInterval(["A", "A", "A", "A", "B"], 2) == 10
    assert s.leastInterval(["A", "B", "C", "D"], 10) == 4
    assert s.leastInterval([], 3) == 0
    for _ in range(500):
        tasks = [random.choice("ABCDE") for _ in range(random.randint(0, 15))]
        n = random.randint(0, 5)
        assert s.leastInterval(tasks, n) == s.leastIntervalHeap(tasks, n), (tasks, n)
    print("all tests passed")
