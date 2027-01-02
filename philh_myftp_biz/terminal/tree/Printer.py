# Copyright (c) 2026 Phil Hunt

from ...functools.force_types import force_in_types
from ...functools import SupportsStr
from ...db import Color

__all__ = [
    "RunFile",
    "Error",
    "xitem",
]

@force_in_types
def RunFile(
    path: str,
    args: tuple = ()
) -> None:
    print(f'Running: {path} {args}')

@force_in_types
def Error(
    name: str,
    mess: str = ''
) -> None:        
    print(f'<{name}> {mess}')

def xitem(
    x:int,
    val: SupportsStr,
    tag: str = None,
    color: Color = Color.DEFAULT,
) -> None:
    print(f'{x:>2d}:', end=' ')
    if tag: print(
        color, 
        f'[{tag}]',
        Color.DEFAULT,
        sep='', end=' ',
    )
    print(val)

