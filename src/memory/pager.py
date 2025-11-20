from collections import OrderedDict


class LRUFrames:
    def __init__(self, n_frames: int):
        self.n = n_frames
        self.frames = OrderedDict()  # page -> proc
        self.faults = 0

    def access(self, proc, page):
        hit = page in self.frames and self.frames[page] == proc
        if hit:
            self.frames.move_to_end(page)
            return True, None

        self.faults += 1
        evicted = None
        if len(self.frames) >= self.n:
            evicted, _ = self.frames.popitem(last=False)
        self.frames[page] = proc
        return False, evicted