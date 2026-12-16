# Copyright (c) 2026 Phil Hunt

from typing import Literal, Iterable
from ..process import Looper
from ..num import nlen
import sys

__all__ = [
    "_modes",
    "ProgressBar",
]

_modes = Literal[
    'SCOUNTER', # Simple Counter
    'FCOUNTER', # Full Counter
    'FSTREAM' # FIle Stream
]

class ProgressBar:

    def __init__(self,
        total: float|Iterable = 0,
        *,
        mode: _modes = 'SCOUNTER',
        label: None|str = None,
        verbose: bool = False
    ) -> None:
        from logger2 import VERBOSE
        from tqdm import tqdm
        
        kwargs: dict = {
            "dynamic_ncols": True,
            "disable": (verbose and not VERBOSE),
            "total": nlen(total),
            "desc": label
        }

        match mode:

            case 'SCOUNTER':
                kwargs['bar_format'] = "{n_fmt}/{total_fmt} | {bar} | {elapsed}"

            case 'FSTREAM':
                kwargs['unit'] = "B"
                kwargs['unit_scale'] = True

        self.tqdm = tqdm(**kwargs)

        self.looper = Looper(self.refresh, .5)

    def write(self, s:str):
        self.refresh()
        self.tqdm.write(s, sys.__stdout__, end="")

    def step(self,
        n: float|Iterable = 1
    ) -> None:
        self.refresh()
        self.tqdm.update(nlen(n))

    def stop(self, *_, **__) -> None:

        self.looper.enabled = False

        self.tqdm.clear()
        self.tqdm.close()

        if sys.stdout is self:
            sys.stdout = sys.__stdout__

    __del__ = stop
    __exit__ = stop

    def refresh(self) -> None:
        if not self.looper.enabled:
            return
        sys.stdout = self
        self.tqdm.clear()
        self.tqdm.refresh()

    @property
    def finished(self) -> bool:

        if self.tqdm.total == 0:
            return False
        else:
            return (self.tqdm.n == self.tqdm.total)

    @property
    def running(self) -> bool:
        return not (self.finished or self.tqdm.disable)

    def __getattr__(self, name:str):
        return getattr(sys.__stdout__, name)

    def __enter__(self) -> 'ProgressBar':
        self.refresh()
        return self

