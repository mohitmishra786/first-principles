"""Bounded waiting jobs for sequential callers."""
from collections import deque


class Jobs:
    def __init__(self, capacity=3):
        if type(capacity) is not int or capacity < 1:
            raise ValueError("capacity must be a positive integer")
        self._capacity = capacity
        self._waiting = deque()

    def offer(self, job):
        """Return False on full with the queue unchanged."""
        if len(self._waiting) >= self._capacity:
            return False
        self._waiting.append(job)
        return True

    def take(self):
        """Remove the oldest waiting job. Raise IndexError on empty."""
        return self._waiting.popleft()
