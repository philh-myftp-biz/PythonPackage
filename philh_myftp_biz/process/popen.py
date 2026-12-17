# Copyright (c) 2026 Phil Hunt

from subprocess import Popen, STDOUT, PIPE, CalledProcessError
from typing import Any, Iterable, Literal, NoReturn
from ..text.uio import UnconsumingIO
from threading import Thread
from os import set_blocking
from time import sleep
import sys

__all__ = [
    "Popen2",
    "STDOUT",
    "PIPE",
]

class Popen2(Popen):

    def __init__(self,
        args: Iterable[Any],
        cwd: Any = None,
        show: bool = True,
        stderr: Literal[PIPE, STDOUT] = PIPE,
    ) -> None:
        
        # =====================================

        if cwd is not None:
            cwd = str(cwd)

        super().__init__(
            args = [str(a) for a in args],
            cwd = cwd,
            stdout = PIPE,
            stderr = stderr,
            bufsize = 0,
        )

        # =====================================

        set_blocking(self.stdout.fileno(), False)
        self.out = UnconsumingIO(self.stdout)

        if stderr == STDOUT:
            self.err = UnconsumingIO("")
        else: 
            set_blocking(self.stderr.fileno(), False)
            self.err = UnconsumingIO(self.stderr)

        self._io_map = {
            self.out: sys.stdout,
            self.err: sys.stderr,
        }

        # =====================================

        self._print_t = None
        if show:
            self._print_t = Thread(
                target = self._print,
                daemon = True
            )
            self._print_t.start()

    @property
    def ok(self) -> bool:
        return self.poll() in (None, 0)
    
    def check(self) -> None | NoReturn:
        if not self.ok:
            raise CalledProcessError(
                self.returncode,
                self.args,
                output = self.out.read(),
                stderr = self.err.read(),
            )

    @property
    def finished(self) -> bool:
        return (not self.running)

    @property
    def running(self) -> bool:
        return self.poll() is None

    def wait(self, timeout:float|None = None) -> int:
        n = super().wait(timeout)
        if self._print_t:
            self._print_t.join()
        return n
    
    def _print(self) -> None:
        while self.running:
            self._flush()
            sleep(.01)
        self._flush()

    def _flush(self):
        for uio, tio in self._io_map.items():
            if (val := uio._read()):
                tio.write(val)
                tio.flush()

