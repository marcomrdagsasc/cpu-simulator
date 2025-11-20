from src.memory.pager import LRUFrames


def test_lru_eviction():
    lru = LRUFrames(n_frames=2)
    hit, ev = lru.access("A", 1)
    assert hit is False and ev is None
    hit, ev = lru.access("A", 2)
    assert hit is False and ev is None

    hit, ev = lru.access("B", 3)
    assert hit is False and ev == 1

    hit, ev = lru.access("A", 2)
    assert hit is True and ev is None

    assert lru.faults == 3