from dataclasses import dataclass, field
from enum import Enum, auto


class PState(Enum):
    NEW = auto()
    READY = auto()
    RUNNING = auto()
    BLOCKED = auto()
    TERMINATED = auto()


@dataclass
class Process:
    pid: int
    arrival_time: int = 0
    bursts: list[int] = field(default_factory=list)
    priority: int = 0
    user: str = "alice"
    state: PState = PState.NEW
    remaining_cpu: int = 0
    idx: int = 0

    def next_cpu_burst(self) -> int:
        return self.bursts[self.idx] if self.idx < len(self.bursts) else 0

    def start_next_cpu_burst(self) -> None:
        self.remaining_cpu = self.next_cpu_burst()

    def consume_cpu_tick(self) -> None:
        if self.remaining_cpu > 0:
            self.remaining_cpu -= 1