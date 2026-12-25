# Copyright (c) 2026 Phil Hunt

from tenacity import retry, stop_after_attempt, wait_fixed, retry_if_exception_type

__all__ = [
    "retryfunc",
]

def retryfunc(
    tries: int = 3,
    interval: int = 0,
    exc: Exception = Exception
): return retry(
    stop = stop_after_attempt(tries),
    wait = wait_fixed(interval),
    retry = retry_if_exception_type(exc)
)
