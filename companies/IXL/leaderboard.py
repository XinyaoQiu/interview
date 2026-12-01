import heapq


class Student:
    def __init__(self, student_id):
        self.id = student_id
        self.count = 0
        self.correct = 0
        self.total_time = 0

    def avg_time(self):
        return self.total_time / self.count

    def eligible(self, min_submissions):
        return self.count >= min_submissions and self.correct * 4 > self.count * 3


class Leaderboard:
    MIN_SUBMISSIONS = 4

    def __init__(self):
        self.students = {}

    def submit(self, student_id, correct, time):
        if student_id not in self.students:
            self.students[student_id] = Student(student_id)
        s = self.students[student_id]
        s.count += 1
        if correct:
            s.correct += 1
        s.total_time += time

    def top3(self):
        heap = []
        for s in self.students.values():
            if not s.eligible(self.MIN_SUBMISSIONS):
                continue
            item = (-s.avg_time(), -s.id)
            if len(heap) < 3:
                heapq.heappush(heap, item)
            elif item > heap[0]:
                heapq.heapreplace(heap, item)
        return [-sid for _, sid in sorted(heap, reverse=True)]


lb = Leaderboard()
for sid, results in {
    1: [(True, 10)] * 4,
    2: [(True, 8)] * 3 + [(False, 8)],
    3: [(True, 5)] * 5,
    4: [(True, 20)] * 4 + [(True, 2)],
    5: [(True, 1)] * 3,
    6: [(True, 7)] * 8,
}.items():
    for correct, time in results:
        lb.submit(sid, correct, time)

print(lb.top3())

for _ in range(3):
    lb.submit(6, False, 7)
print(lb.top3())

lb.submit(5, True, 1)
print(lb.top3())

print(Leaderboard().top3())
