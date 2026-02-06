"""Shared counter state module."""

import threading


class Counter:
    """Thread-safe counter with increment and decrement operations."""

    def __init__(self, initial_value: int = 0):
        self._value = initial_value
        self._lock = threading.Lock()

    @property
    def value(self) -> int:
        """Get current counter value."""
        with self._lock:
            return self._value

    def increment(self) -> int:
        """Increment counter by 1 and return new value."""
        with self._lock:
            self._value += 1
            return self._value

    def decrement(self) -> int:
        """Decrement counter by 1 and return new value."""
        with self._lock:
            self._value -= 1
            return self._value

    def reset(self) -> int:
        """Reset counter to 0 and return new value."""
        with self._lock:
            self._value = 0
            return self._value


# Global shared counter instance
counter = Counter()
