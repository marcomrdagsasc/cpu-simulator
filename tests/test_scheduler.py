from src.core.scheduler import RoundRobin, FIFO


def test_rr_quantum():
    rr = RoundRobin(quantum=4)
    rr.add("p1")
    rr.add("p2")

    assert rr.next() == "p1"
    assert rr.next() == "p1"
    assert rr.next() == "p1"
    assert rr.next() == "p1"
    assert rr.next() == "p2"
    assert rr.next() == "p2"
    assert rr.next() == "p2"
    assert rr.next() == "p2"
    assert rr.next() == None

def test_rr_quantum_y_preemption_extension():
    rr = RoundRobin(quantum=2)
    rr.add("p1")
    rr.add("p2")

    assert rr.next() == "p1"
    assert rr.next() == "p1"
    assert rr.next() == "p2"
    rr.preempt_if_needed(finished=False)
    assert rr.next() == "p2"
    assert rr.next() == "p2"
    assert rr.next() == None


def test_rr_quantum_y_preemption_finished():
    rr = RoundRobin(quantum=2)
    rr.add("p1")
    rr.add("p2")

    assert rr.next() == "p1"
    assert rr.next() == "p1"
    assert rr.next() == "p2"
    rr.preempt_if_needed(finished=True)
    assert rr.next() == None
    assert rr.next() == None

def test_rr_quantum_y_preemption_finished_continue():
    rr = RoundRobin(quantum=2)
    rr.add("p1")
    rr.add("p2")

    assert rr.next() == "p1"
    rr.preempt_if_needed(finished=True)
    assert rr.next() == "p2"
    assert rr.next() == "p2"
    assert rr.next() == None


def test_rr_quantum_y_preemption():
    rr = RoundRobin(quantum=2)
    rr.add("p1")
    rr.add("p2")

    assert rr.next() == "p1"
    assert rr.next() == "p1"
    rr.preempt_if_needed(finished=False)
    assert rr.next() == "p2"


# def test_fifo_orden_simple():
#     fifo = FIFO()
#     fifo.add("p1")
#     fifo.add("p2")

#     assert fifo.next() == "p1"
#     assert fifo.next() == "p2"
#     assert fifo.next() is None