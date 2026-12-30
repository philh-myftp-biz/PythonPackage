# Copyright (c) 2026 Phil Hunt

from subprocess import DEVNULL, CREATE_NO_WINDOW, CREATE_NEW_PROCESS_GROUP, CREATE_BREAKAWAY_FROM_JOB
from typing import Literal, TYPE_CHECKING, Any, TypedDict
from ..text.uio import UnconsumingIO
from sys import executable
from copy import deepcopy

if TYPE_CHECKING:
    from ..pc import Path

__all__ = [
    "Terminal",
    "_TerminalMap",
    "TerminalMap",
    "SubProcess",
    "Run",
    "RunHidden",
    "Start",
    "StartHidden",
    "StartDetached",
]

class Terminal(TypedDict):
    args: tuple[str, ...]
    exts: tuple[str, ...]

_TerminalMap: dict[str, Terminal] = {

    'cmd': {
        'args': ('cmd', '/c'),
        'exts': ('exe', 'bat')
    },

    'ps': {
        'args': ('Powershell', '-Command'),
        'exts': ()
    },

    'psfile': {
        'args': ('Powershell', '-File'),
        'exts': ('ps1',)
    },

    'py': {
        'args': (executable,),
        'exts': ('py',)
    },

    'pym': {
        'args': (executable, '-m'),
        'exts': ()
    },

    'vbs': {
        'args': ('wscript',),
        'exts': ('vbs',)
    }

}

TerminalMap = deepcopy(_TerminalMap)

class SubProcess:

    _hide: bool
    _wait: bool
    _detach: bool

    def __init__(self,
        *args: 'str|Path',
        terminal: None|Literal['cmd', 'ps', 'psfile', 'py', 'pym', 'vbs'] = 'cmd',
        dir: 'Path|None' = None
    ) -> None:
        from ..array import stringify
        from .popen import Popen2
        from logger2 import Log
        from ..pc import Path

        # =====================================

        if isinstance(terminal, str):
            _terminal = TerminalMap[terminal]

        elif terminal is None:
            ext = Path(args[0]).ext
            _terminal = next(
                (t for t in TerminalMap.values() if (ext in t['exts'])),
                TerminalMap['cmd']
            )

        args = [*_terminal['args'], *stringify(args)]
        
        # =====================================

        Log.VERB(f'Running Subprocess:\n{args=}\n{dir=}\nhide={self._hide}\nwait={self._wait}')

        kwargs = {}
        if self._detach:
            kwargs['stdin'] = DEVNULL
            kwargs['stdout'] = DEVNULL
            kwargs['stderr'] = DEVNULL
            kwargs['creationflags'] = CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP | CREATE_BREAKAWAY_FROM_JOB

        self._process = Popen2(
            args = args, 
            cwd = dir,
            show = not self._hide,
            **kwargs,
        )

        self.stop = self._process.kill
        self.wait = self._process.wait
        self.send = self._process.communicate
        self.stdout = self._process.out
        self.stderr = self._process.err

        # =====================================

        if self._wait:
            self.wait()

    @property
    def finished(self) -> bool:
        return self._process.finished

    def output(self,
        format: Literal['json', 'hex'] = None,
        stream: Literal['out', 'err'] = 'out'
    ) -> 'str | dict | list | bool | Any':
        """Read the output from the Subprocess"""
        from ..text import hex
        from .. import json

        _stream: UnconsumingIO = getattr(self, 'std'+stream)

        output = _stream.read()

        if format == 'json':
            return json.loads(output)
        
        elif format == 'hex':
            return hex.decode(output)
        
        else:
            return output

    @property
    def running(self) -> bool:
        return self._process.running
    
    def __getstate__(self):

        state = self.__dict__.copy()

        state.pop('_process', 0)
        state.pop('stop', 0)
        state.pop('wait', 0)
        state.pop('send', 0)

        return state

class Run(SubProcess):
    _hide = False
    _wait = True
    _detach = False

class RunHidden(SubProcess):
    _hide = True
    _wait = True
    _detach = False

class Start(SubProcess):
    _hide = False
    _wait = False
    _detach = False

class StartHidden(SubProcess):
    _hide = True
    _wait = False
    _detach = False

class StartDetached(SubProcess):
    _hide = True
    _wait = False
    _detach = True

