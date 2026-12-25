# Copyright (c) 2026 Phil Hunt

from tenacity import retry, stop_after_attempt, wait_fixed, retry_if_exception_type
from typing import Any

__all__ = [
    "retryfunc",
    "fallback",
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

def fallback(
    exception: tuple[type[BaseException], ...] = (Exception),
    default_value: Any = None,
): return retry(
    stop = stop_after_attempt(1),
    retry = retry_if_exception_type(exception),
    retry_error_callback = lambda _: default_value,
)

