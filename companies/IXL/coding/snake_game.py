from collections import deque


class SnakeGame:
    DIRS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}

    def __init__(self, width, height, food):
        self.width = width
        self.height = height
        self.food = food
        self.food_idx = 0
        self.body = deque([(0, 0)])
        self.occupied = {(0, 0)}
        self.score = 0
        self.dead = False

    def move(self, direction):
        if self.dead:
            return -1
        dr, dc = self.DIRS[direction]
        r, c = self.body[0]
        head = (r + dr, c + dc)

        if not (0 <= head[0] < self.height and 0 <= head[1] < self.width):
            self.dead = True
            return -1

        eats = self.food_idx < len(self.food) and list(head) == self.food[self.food_idx]
        if eats:
            self.score += 1
            self.food_idx += 1
        else:
            self.occupied.remove(self.body.pop())

        if head in self.occupied:
            self.dead = True
            return -1

        self.body.appendleft(head)
        self.occupied.add(head)
        return self.score


game = SnakeGame(3, 2, [[1, 2], [0, 1]])
print([game.move(d) for d in "RDRULU"])

game = SnakeGame(2, 2, [[0, 1], [1, 1], [1, 0]])
print([game.move(d) for d in "RDLURD"])

game = SnakeGame(2, 2, [[0, 1], [1, 1], [1, 0], [0, 0]])
print([game.move(d) for d in "RDLU"])

game = SnakeGame(2, 1, [])
print([game.move(d) for d in "RRL"])
