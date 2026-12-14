"""Finite linearizability checker and a synchronized recording adapter."""

from collections import deque
from dataclasses import dataclass
from itertools import permutations
from threading import Lock


@dataclass(frozen=True)
class Call:
    client: int
    start: int
    end: int
    operation: str
    value: str | None
    result: str | None


def linearizable(calls):
    """Return whether a completed, well-formed bounded history has a FIFO ordering."""
    if len(calls) > 6 or len({call.client for call in calls}) > 2:
        raise ValueError("history exceeds six calls or two clients")
    for call in calls:
        if call.start >= call.end or call.operation not in ("put", "take"):
            raise ValueError("invalid completed call")
        if call.operation == "put" and (
            not isinstance(call.value, str) or call.result is not None
        ):
            raise ValueError("invalid put")
        if call.operation == "take" and (
            call.value is not None
            or (call.result is not None and not isinstance(call.result, str))
        ):
            raise ValueError("invalid take")
    for client in {call.client for call in calls}:
        client_calls = sorted(
            (call for call in calls if call.client == client), key=lambda c: c.start
        )
        if any(a.end >= b.start for a, b in zip(client_calls, client_calls[1:])):
            raise ValueError(
                "client calls must be sequential with distinct event times"
            )
    if len({t for call in calls for t in (call.start, call.end)}) != 2 * len(calls):
        raise ValueError("event times must be unique")
    for order in permutations(range(len(calls))):
        positions = {index: position for position, index in enumerate(order)}
        if any(
            a.end < b.start and positions[i] > positions[j]
            for i, a in enumerate(calls)
            for j, b in enumerate(calls)
        ):
            continue
        model: tuple[str | None, ...] = ()
        for index in order:
            call = calls[index]
            if call.operation == "put":
                model += (call.value,)
            elif call.result == (model[0] if model else None):
                model = model[1:]
            else:
                break
        else:
            return True
    return False


class RecordingQueue:
    """Serialize queue operations while recording invocation and response events."""

    def __init__(self):
        self._lock = Lock()
        self._clock_lock = Lock()
        self._clock = 0
        self._queue: deque[str] = deque()
        self.calls = []

    def _tick(self):
        with self._clock_lock:
            self._clock += 1
            return self._clock

    def call(self, client, operation, value=None):
        if operation not in ("put", "take"):
            raise ValueError("unknown operation")
        if operation == "put" and not isinstance(value, str):
            raise ValueError("put needs a string")
        if operation == "take" and value is not None:
            raise ValueError("take has no value")
        start = self._tick()
        with self._lock:
            if operation == "put":
                self._queue.append(value)
                result = None
            else:
                result = self._queue.popleft() if self._queue else None
        end = self._tick()
        with self._lock:
            self.calls.append(Call(client, start, end, operation, value, result))
        return result
