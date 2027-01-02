# Copyright (c) 2026 Phil Hunt

from typing import Callable, Iterable

__all__ = [
    "SortFunc",
    "FilterFunc",
    "is_sublist",
    "stringify",
]

type SortFunc[T] = Callable[
    [T],
    int | float | list[int | float] | tuple[int | float]
]

type FilterFunc[T] = Callable[[T], bool]

#========================================================

def is_sublist(sub:list, main:list):
    n = len(sub)
    return any(main[i : i + n] == sub for i in range(len(main) - n + 1))

def stringify(iterable: Iterable) -> list[str]:

    array = list(iterable)

    for x, item in enumerate(array):
        array[x] = str(item)

    return array

