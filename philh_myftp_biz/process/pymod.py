# Copyright (c) 2026 Phil Hunt

from ..functools import force_in_types
from .psutil import rscan, Process
from typing import Generator
from ..pc.Path import Path

__all__ = [
    "PyModule",
]

class PyModule:

    @force_in_types
    def __init__(self, path: Path):
        self.cwd = path.parent
        self.name = path.name

    @property
    def procs(self) -> Generator[Process, None, None]:
        from ..array import is_sublist

        sublist = ['-m', self.name]

        for proc in rscan(attrs=['cwd', 'cmdline']):
            _cwd = proc.info.get('cwd')
            _cmd = proc.info.get('cmdline') or []
            if (_cwd == self.cwd) and is_sublist(sublist, _cmd):
                
                if proc.is_running():
                    yield proc
                
                for p in proc.descendants:
                    if p.is_running():
                        yield p

                break

    def stop(self) -> None:
        for p in reversed(list(self.procs)):
            p.terminate()

    @property
    def exists(self) -> bool:
        return next(self.procs, None) is not None

