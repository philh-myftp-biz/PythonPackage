# Copyright (c) 2026 Phil Hunt

from ..text.uio import UnconsumingIO
from subprocess import Popen, PIPE
from typing import Any, Iterable
from threading import Thread
from time import sleep

import sys

__all__ = ['Popen2']

class Popen2(Popen):

    def __init__(self,
        args: Iterable[Any],
        cwd: Any = None,
        show: bool = True,
    ) -> None:
        
        # =====================================

        if cwd is not None:
            cwd = str(cwd)

        super().__init__(
            args = [str(a) for a in args],
            cwd = cwd,
            stdout = PIPE,
            stderr = PIPE,
            text = True,
            errors = 'ignore'
        )

        # =====================================

        self.out = UnconsumingIO(self.stdout)
        self.err = UnconsumingIO(self.stderr)

        # =====================================

        self._print_t = None
        if show:
            self._print_t = Thread(
                target = self._print,
                daemon = True
            )
            self._print_t.start()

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
            
            sys.stdout.write(self.out.read())
            sys.stdout.flush()
            
            sys.stderr.write(self.err.read())
            sys.stderr.flush()
            sleep(.01)

