# Copyright (c) 2026 Phil Hunt

from diskcache import Cache as DSKCache
from cachetools import TTLCache
from ...pc.Path.lib import loc
from typing import Any, cast
from sys import maxsize

__all__ = [
    "TransitoryCache",
]

class TransitoryCache[T]:

    _store: DSKCache | TTLCache

    @classmethod
    def DISK(cls, *,
        id: Any = 0, 
        expire: int = 18_000,
    ): return cls(
        expire = expire,
        store = DSKCache((loc.cache / id).path),
    )

    @classmethod
    def MEMORY(cls, *,
        expire: int = 18_000,
    ): return cls(
        expire = expire,
        store = TTLCache(maxsize=maxsize, ttl=expire),
    )

    def __init__(self, *,
        expire: int,
        store: DSKCache | TTLCache,
    ) -> None:
        self._expire = expire
        self._store = store

    def __contains__(self, key: str) -> bool:
        return key in self._store

    def __getitem__(self, key: str) -> T:
        return cast(T, self._store[key])

    def __setitem__(self, key: str, value: T) -> None:
        if isinstance(self._store, DSKCache):
            self._store.set(key, value, retry=True, expire=self._expire)
        else:
            self._store[key] = value
