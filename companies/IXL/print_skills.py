from collections import Counter


class Skill:
    def __init__(self, name, subject, priority):
        self.name = name
        self.subject = subject
        self.priority = priority


def print_skills(skills, num):
    total = Counter(s.subject for s in skills)
    ranked = sorted(skills, key=lambda s: -s.priority)

    shown = Counter()
    lines = bad = best = 0
    for k, s in enumerate(ranked, 1):
        before, n = shown[s.subject], total[s.subject]
        after = before + 1
        shown[s.subject] = after
        lines += 1 + (before == 0) + (after < n) - (0 < before < n)
        bad += (after == 1 and n > 1) - (before == 1 and n > 1)
        if lines > num:
            break
        if bad == 0:
            best = k

    groups = {}
    for s in ranked[:best]:
        groups.setdefault(s.subject, []).append(f"{s.name} {s.priority}")

    out = []
    for subject, rows in groups.items():
        out.append(f"{subject}:")
        out.extend(rows)
        if len(rows) < total[subject]:
            out.append(f"and {total[subject] - len(rows)} more")
    return out


skills = [
    Skill("algebra", "math", 9),
    Skill("geometry", "math", 8),
    Skill("calculus", "math", 2),
    Skill("music", "art", 7),
    Skill("run", "pe", 6),
    Skill("swim", "pe", 5),
]
for num in [5, 8, 9, 13]:
    print(f"num = {num}")
    print("\n".join(print_skills(skills, num)))
    print()
