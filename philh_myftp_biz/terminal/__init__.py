# Copyright (c) 2026 Phil Hunt

from typing import Literal, TYPE_CHECKING, Callable
from functools import cache
from sys import platform
from ..db import Color

if TYPE_CHECKING:
    from ..pc.Path import Path

__all__ = [
    "platform",
    "stdout",
    "stderr",
    "ProgressBar",
    "Args",
    "KIC",
    "Log",
    "_cls_hex",
    "_cls_cmd",
    "setTitle",
    "width",
    "del_last_line",
    "is_elevated",
    "elevate",
    "write",
    "print",
    "input",
    "pause",
    "dash",
    "cls",
    "warn",
    "get_module",
    "main_module",
    "set_package",
    "script_file",
]

from sys import stdout, stderr

from .ProgressBar import ProgressBar
from .Args import Args
from .KIC import KIC
from logger2 import Log

#========================================================

_cls_hex = '8005951a000000000000008c162a2a2a20436c656172205465726d696e616c202a2a2a942e'
_cls_cmd: str = ("cls" if platform=='win32' else "clear")

#========================================================

setTitle: Callable[[str], None]

if platform == "win32":
    from ctypes import windll
    setTitle = windll.kernel32.SetConsoleTitleW

#========================================================

def width() -> int:
    """Get the # of columns in the terminal"""
    from shutil import get_terminal_size

    return get_terminal_size().columns

def del_last_line() -> None:
    """Clear the previous line in the terminal"""
    
    print(
        "\033[A{}\033[A\n".format(' ' * width()),
        end = ''
    )

#========================================================

def is_elevated() -> bool:
    """Check if the current execution has Administrator Access"""
    from ctypes import windll

    try:
        return windll.shell32.IsUserAnAdmin()
    except:
        return False
    
def elevate() -> None:
    """Restart the current execution as Administrator"""
    from elevate import elevate

    if not is_elevated():
        elevate()

#========================================================

def write(
    text: str,
    stream: Literal['out', 'err'] = 'out',
    flush: bool = True
) -> None:
    """Write text to the sys.stdout or sys.stderr buffer"""
    from io import StringIO
    import sys
    
    _stream: StringIO = getattr(sys, 'std'+stream)
    
    _stream.write(text)

    if flush:
        _stream.flush()

def print(
    *args:str,
    pause: bool = False,
    color: Color = Color.DEFAULT,
    sep: str = ' ',
    end: str = '\n',
    overwrite: bool = False
) -> None:
    """Wrapper for built-in print function"""
    from io import StringIO
    
    if overwrite:
        end = ''
        del_last_line()
    
    msg = StringIO()
    msg.write(color)
    msg.write(sep.join(args))
    msg.write(Color.DEFAULT)
    msg.write(end)

    if pause:
        input(prompt=msg.getvalue())
    else:
        write(text=msg.getvalue())

#========================================================

def input[D] (
    prompt: str,
    timeout: int = None,
    default: D = None
) -> D | str:
    """
    Ask for user input from the terminal

    Will return default upon timeout
    """
    from inputimeout import inputimeout, TimeoutOccurred
    from builtins import input

    if timeout:

        try:
            return inputimeout(
                prompt = prompt,
                timeout = timeout
            )
        except TimeoutOccurred:
            return default
    
    else:
        return input(prompt)

def pause() -> None:
    """Pause the execution and wait for user input"""
    from os import system
    from ..pc import OS

    if OS == 'windows':
        system('pause')
    else:
        system('read -n 1 -r -s -p "Press any key to continue . . ."')

#========================================================

# @dead-code-ignore
def dash(p:int=100) -> None:
    """
    Print dashes to the terminal

    (p is the % of the terminal width)

    Ex: dash(50) -> |-------------             |

    """
    
    print(width() * (p//100) * '-')

# @dead-code-ignore
def cls() -> None:
    """
    Clear the terminal window

    (Prints a hexidecimal value so it can be detected from a subprocess)
    """
    from os import system
    from ..pc import OS

    print(_cls_hex)
    system(_cls_cmd)

# @dead-code-ignore
def warn(exc: Exception) -> None:
    """Print an exception to the terminal without stopping the execution"""
    from traceback import print_exception
    from io import StringIO
    
    IO = StringIO()

    print_exception(exc, file=IO)

    write(IO.getvalue(), 'err')

#========================================================

def get_module(name: str):
    from sys import modules

    mod = modules.get(name)

    if hasattr(mod, '__file__'):
        return mod

@cache
def main_module():
    from _frozen_importlib import _module_locks
    from types import ModuleType

    mod = get_module('__main__')

    if mod is None:
        fullname: str = next(iter(_module_locks), '')
        name: str = fullname.split('.')[0]
        mod = get_module(name)

    if mod is None:
        mod = ModuleType('')

    return mod

# @dead-code-ignore
def set_package(path:'str|Path'):
    from ..pc.Path import Path
    import sys

    path = Path(path)
    sys.path.insert(0, str(path.parent))
    main_module().__package__ = path.name


@cache
# @dead-code-ignore
def script_file():
    from sys import executable
    from ..pc import Path

    mod = main_module()

    if hasattr(mod, '__file__'):
        return Path(mod.__file__)
    else:
        return Path(executable)

#========================================================
