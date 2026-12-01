class Server:
    def __init__(self):
        self.score = 0
        self.next_seq = 1
        self.pending = {}
        self.outbox = []

    def handleMessage(self, msg):
        seq = msg[0]
        if seq < self.next_seq or seq in self.pending:
            return
        self.pending[seq] = msg
        while self.next_seq in self.pending:
            _, kind, delta = self.pending.pop(self.next_seq)
            if kind == "update":
                self.score = max(0, min(100, self.score + delta))
            else:
                self.outbox.append((self.next_seq, self.score))
            self.next_seq += 1


class Client:
    def __init__(self):
        self.seq = 0
        self.outbox = []

    def update(self, delta):
        self.seq += 1
        self.outbox.append((self.seq, "update", delta))

    def report(self):
        self.seq += 1
        self.outbox.append((self.seq, "report", None))


client = Client()
client.update(10)
client.update(95)
client.report()
client.update(-15)
client.report()
server = Server()
for i in [4, 2, 0, 3, 1]:
    server.handleMessage(client.outbox[i])
print(server.outbox)
