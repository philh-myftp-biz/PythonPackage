# Copyright (c) 2026 Phil Hunt

from typing import TYPE_CHECKING
from .lib import Ring, Key

__all__ = [
    "Ring",
    "Key",
]

if TYPE_CHECKING:
    from . import lib

    class Key[T](lib.Key):

        def read(self) -> T | None: ...
        
        def save(self, arg0:T) -> None: ...

    class Ring[T](lib.Ring):

        def Key(self, arg0: str) -> Key[T]: ...
        
        def __getitem__(self, arg0: str) -> Key[T]: ...

