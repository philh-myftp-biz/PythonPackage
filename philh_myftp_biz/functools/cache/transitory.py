# Copyright (c) 2026 Phil Hunt

from typing import Any, cast, Callable
from ...pc.Path.lib import loc
from diskcache import Cache

__all__ = [
    "TransitoryCache",
]

class TransitoryCache[T](Cache):

    def __init__(self, 
        id: Any = 0, 
        expire: int = 18_000
    ) -> None:
        self._expire = expire
        super().__init__((loc.cache / id).path)
    
    def __getitem__(self, key: str) -> T:
        return cast(T, super().__getitem__(key))

    def __setitem__(self, key: str, value: T) -> None:
        self.set(key, value, retry=True, expire=self._expire)

    def memoize[**P](self, func: Callable[P, T]) -> Callable[P, T]:
        return super().memoize(expire=self._expire)(func) # pyright: ignore[reportReturnType]

