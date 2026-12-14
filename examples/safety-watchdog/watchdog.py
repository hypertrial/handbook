"""Simulated sensor watchdog. Time is integer milliseconds."""


def safe_state_after_disconnect(elapsed_ms, deadline_ms=1000):
    return elapsed_ms >= deadline_ms
