import heapq
from collections import defaultdict


def schedule(courses):
    indegree = {}
    priority = {}
    children = defaultdict(list)
    for cid, pri, deps in courses:
        priority[cid] = pri
        indegree[cid] = len(deps)
        for d in deps:
            children[d].append(cid)

    heap = [(-priority[c], c) for c in indegree if indegree[c] == 0]
    heapq.heapify(heap)
    order = []
    while heap:
        _, c = heapq.heappop(heap)
        order.append(c)
        for nxt in children[c]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                heapq.heappush(heap, (-priority[nxt], nxt))
    return order

class TaskScheduler:
    def __init__(self):
        self.indeg = {}
        self.priority = {}
        self.children = defaultdict(list)

    def add(self, t, pri, deps):
        if t in self.indeg:
            return False
        if not all(d in self.indeg for d in deps):
            return False
        
        self.indeg[t] = len(deps)
        self.priority[t] = pri
        for d in deps:
            self.children[d].append(t)
        
        return True

    def run(self):
        indeg = self.indeg.copy()
        heap = [(-self.priority[t], t) for t in indeg if indeg[t] == 0]
        heapq.heapify(heap)

        ans = []
        while heap:
            _, t = heapq.heappop(heap)
            ans.append(t)
            for child in self.children[t]:
                indeg[child] -= 1
                if indeg[child] == 0:
                    heapq.heappush(heap, (-self.priority[child], child))

        return ans
        

print(schedule([[1, 5, [2]], [2, 0, []]]))
print(schedule([[1, 5, [2]], [2, 10, []], [3, 20, [1, 2]], [4, 0, [2]]]))
print(schedule([[1, 1, []], [2, 3, []], [3, 2, []]]))
print(schedule([[1, 7, []], [2, 7, []]]))
print(schedule([[1, 100, [2]], [2, 0, []], [3, 50, []]]))
print(schedule([]))
