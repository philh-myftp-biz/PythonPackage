from operator import itemgetter
from itertools import chain

__all__ = [
    "SliceGetter",
]

class SliceGetter:

    slices: tuple[slice, ...]
    _get: itemgetter

    def __init__(self, *slices:slice) -> None:
        self.slices = slices or (slice(0, 0),)
        self._get = itemgetter(*self.slices)

    def __call__[T](self, obj:list[T]) -> list[T]:
        res: list = self._get(obj)
        if len(self.slices) > 1:
            res = list(chain(*res))
        return res

