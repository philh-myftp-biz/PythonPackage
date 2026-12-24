# Copyright (c) 2026 Phil Hunt

from ..functools import force_in_types
from .SysTask import rscan, Process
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
    def procs(self) -> list[Process]:
        from ..array import is_sublist

        _procs: list[Process] = []
        sublist = ['-m', self.name]

        for proc in rscan():
            if (proc.cwd == self.cwd) and is_sublist(sublist, proc.cmdline):
                _procs += proc,
                _procs += proc.descendants
                break

        return list(filter(
            lambda p: p.is_running(),
            _procs
        ))

    def stop(self) -> None:
        for p in reversed(self.procs):
            p.terminate()

    @property
    def exists(self) -> bool:
        return len(self.procs) > 0

