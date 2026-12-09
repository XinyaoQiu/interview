import heapq
from collections import defaultdict
import threading

class TaskScheduler:
    def __init__(self):
        self.indeg = {}
        self.priority = {}
        self.children = defaultdict(list)
        self.lock = threading.Lock()

    def add(self, t, pri, deps):
        with self.lock:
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
        with self.lock:
            indeg = self.indeg.copy()
            children = self.children.copy()
            priority = self.priority.copy()
        
        heap = [(-priority[t], t) for t in indeg if indeg[t] == 0]
        heapq.heapify(heap)
        ans = []
        while heap:
            _, t = heapq.heappop(heap)
            ans.append(t)
            for child in children[t]:
                indeg[child] -= 1
                if indeg[child] == 0:
                    heapq.heappush(heap, (-priority[child], child))

        return ans
