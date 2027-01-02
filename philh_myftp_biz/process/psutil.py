# Copyright (c) 2026 Phil Hunt

__all__ = [
    "AccessErrors",
    "rscan",
    "cpu_limiter",
    "Process",
]

from psutil import process_iter, NoSuchProcess, AccessDenied
from psutil import Process as _Process

from typing import TYPE_CHECKING, Iterable
from functools import cached_property
from fnmatch import fnmatch

if TYPE_CHECKING:
    from cpulimiter import CpuLimiter
    from ..pc.Path import Path

AccessErrors: tuple[Exception, ...] = (AccessDenied, NoSuchProcess)

def rscan(
    mutable: bool = False,
    attrs: list[str] = [],
):
    for proc in process_iter(attrs=attrs):
        try:
            p = Process(proc.pid)
            p.info = proc.info
            if (not mutable) or p.is_mutable:
                yield p
        except AccessErrors:
            pass

cpu_limiter: 'CpuLimiter' = None

class Process(_Process):

    _cpu_limit = 100

    @staticmethod
    def from_name(pat:str) -> Iterable['Process']:
        return filter(
            lambda p: fnmatch((p.info.get("name") or ""), pat),
            rscan(attrs=["name"])
        )

    def kill(self, recurse:bool=False):
        if recurse:
            for proc in self.descendants:
                _Process.kill(proc)
        super().kill()

    @property
    def is_mutable(self) -> bool:
        try:
            cpu = self.cpu_affinity()
            self.cpu_affinity(cpu)
            return True
        except AccessErrors:
            return False

    @property
    def is_readable(self) -> bool:
        return (None not in [self.cwd, self.cmdline])

    @cached_property
    def cwd(self) -> 'Path|None':
        from ..pc import Path
        try:
            return Path(super().cwd())
        except AccessErrors:
            pass

    @cached_property
    def cmdline(self) -> list[str] | None:
        try:
            return super().cmdline()
        except AccessErrors:
            pass

    @property
    def children(self) -> list['Process']:
        try:
            return [Process(p.pid) for p in super().children()]
        except AccessErrors:
            return []

    @property
    def descendants(self) -> list['Process']:
        try:
            return [Process(p.pid) for p in super().children(recursive=True)]
        except AccessErrors:
            return []

    def cpu_limit(self, percent:int=None) -> None:
        from cpulimiter import CpuLimiter

        global cpu_limiter

        if cpu_limiter is None:
            cpu_limiter = CpuLimiter()
        
        if percent is None:
            return # TODO return current percent
        
        if not (1 <= percent <= 100):
            raise ValueError("Percentage must be between 1 and 100")

        if self._cpu_limit != percent:
            
            self._cpu_limit = percent

            cpu_limiter.add(
                pid = self.pid,
                limit_percentage = percent
            )

    def __eq__(self, other:'_Process'):
        return self.__getstate__() == Process.__getstate__(other)

    def __getstate__(self):
        return {
            'pid': self.pid,
            'name': self.name(),
            'ctime': self.create_time(),
        }

    def __setstate__(self, state:dict):
        super().__init__(state['pid'])
        if self.create_time() != state['ctime']:
            raise NoSuchProcess(state['pid'], state['name'])

