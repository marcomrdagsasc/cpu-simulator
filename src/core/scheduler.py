from collections import deque


class FIFO:
    def __init__(self):
        self.q = deque()

    def add(self, p):
        self.q.append(p)

    def next(self):
        if not self.q:
            return None
        return self.q.popleft()


class RoundRobin:
    def __init__(self, quantum: int = 4):
        self.q = deque()
        self.quantum = quantum
        self.slice = 0
        self.cur = None

    def add(self, p):
        self.q.append(p)

    def next(self):
        if self.slice == 0:
            if self.q:
                self.cur = self.q.popleft()
                self.slice = self.quantum
            else:
                if self.cur is None:
                    return None
                self.cur = None
                return None
        self.slice -= 1
        return self.cur

    def preempt_if_needed(self, finished: bool = False):
        if finished:
            self.slice = 0
            self.cur = None
            return
        if self.cur is None:
            return
        if self.slice == 0:
            self.q.append(self.cur)
            self.cur = None
            return
        self.slice = self.quantum