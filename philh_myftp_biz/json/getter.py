# Copyright (c) 2026 Phil Hunt

from operator import itemgetter
from itertools import chain
from typing import overload
from ..num import is_int

__all__ = [
    "SliceGetter",
    "NULLSLICE",
]

class SliceGetter(list[slice]):

    _get: itemgetter

    @overload
    def __init__(self, slices: str, /) -> None: ...

    @overload
    def __init__(self, *slices: slice) -> None: ...

    def __init__(self, *slices: slice | str) -> None:
        if slices and isinstance(slices[0], str):
            slices = self.from_string(slices[0])
        super().__init__(slices)
        if slices:
            self._get = itemgetter(*slices)
        else:
            self._get = itemgetter(slice(0, 0))

    @classmethod
    def from_string(cls, string: str):
        """
        Parse a string into a list of slices or integers

        EXAMPLES:
        ```
        '.'    : [slice(0, None)]
        '7'    : [slice(7, 8)]
        '..3'  : [slice(0, 4)]
        '5..'  : [slice(5, None)]
        '3..5' : [slice(3, 6)]
        '1,3'  : [slice(1, 2), slice(3, 4)]
        ```
        """

        if string == '.':
            return SliceGetter(slice(0, None))

        elif is_int(string):
            return SliceGetter(slice(
                int(string),
                int(string) + 1
            ))

        elif ',' in string:
            slices: list[slice] = []
            for p in string.split(','):
                slices += cls.from_string(p)
            return SliceGetter(*slices)

        elif string.startswith('..'):
            return SliceGetter(slice(
                0,
                int(string[2:]) + 1
            ))

        elif string.endswith('..'):
            return SliceGetter(slice(
                int(string[:-2]),
                None
            ))

        elif '..' in string:
            parts = string.split('..')
            return SliceGetter(slice(
                int(parts[0]),
                int(parts[1]) + 1
            ))

        else:
            return SliceGetter()

    def __call__[T](self, obj:list[T]) -> list[T]:
        res: list = self._get(obj)
        if self.__len__() > 1:
            res = list(chain(*res))
        return res

