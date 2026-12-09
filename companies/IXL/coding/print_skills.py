from collections import Counter, defaultdict
import heapq


class Skill:
    def __init__(self, name, subject, priority):
        self.name = name
        self.subject = subject
        self.priority = priority


def print_skills(skills, num):
    total = Counter(s.subject for s in skills)
    heap = [(-s.priority, i, s) for i, s in enumerate(skills)]
    heapq.heapify(heap)

    shown = Counter()
    ranked = []
    lines = bad = best = k = 0
    while heap:
        k += 1
        _, _, s = heapq.heappop(heap)
        ranked.append(s)
        before, n = shown[s.subject], total[s.subject]
        shown[s.subject] = before + 1
        if before == 0:
            lines += 2 if n == 1 else 3
        elif before < n - 1:
            lines += 1
        if before == 0 and n > 1:
            bad += 1
        if before == 1 and n > 1:
            bad -= 1
        if lines > num:
            break
        if bad == 0:
            best = k

    groups = defaultdict(list)
    for s in ranked[:best]:
        groups[s.subject].append(s.name)

    for subject, names in groups.items():
        n = total[subject]
        print(f"{subject}:")
        for name in names:
            print(f"  {name}")
        if n > len(names):
            print(f"  and {n - len(names)} more")