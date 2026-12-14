"""A small, single-threaded bounded FIFO queue for the assurance example."""

from collections import deque


class BoundedQueue:
    """Store strings in insertion order up to a fixed positive capacity."""

    def __init__(self, capacity: int):
        if type(capacity) is not int:
            raise TypeError("capacity must be an integer")
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._capacity = capacity
        self._items: deque[str] = deque()

    def put(self, item: str) -> bool:
        """Append an item, returning False without changing a full queue."""
        if not isinstance(item, str):
            raise TypeError("item must be a string")
        if len(self._items) == self._capacity:
            return False
        self._items.append(item)
        return True

    def take(self) -> str | None:
        """Remove the oldest item, or return None if the queue is empty."""
        if not self._items:
            return None
        return self._items.popleft()

    def snapshot(self) -> tuple[str, ...]:
        """Return the queued items in removal order."""
        return tuple(self._items)
