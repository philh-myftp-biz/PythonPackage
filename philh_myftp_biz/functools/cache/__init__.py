# Copyright (c) 2026 Phil Hunt

from functools import cached_property as _cached_property
from .prop import cached_property, cached_property_ttl
from .transitory import TransitoryCache
from ...pc.Path.lib import loc
from diskcache import Cache
from typing import Any

__all__ = [
    "TransitoryCache",
    "cached_property",
    "cached_property_ttl",
    "clear_cache",
    "diskcache",
]

def clear_cache(instance: Any) -> None:

    for name, value in vars(instance).items():

        if isinstance(value, _cached_property):

            delattr(instance, name)

# ======================================

class _diskcache:

    def __call__(self, 
        expire: int|None = None
    ):

        if not hasattr(self, 'cache'):
            self.cache = Cache(loc.cache.path)

        return self.cache.memoize(expire=expire)

diskcache = _diskcache()

# ======================================

