import typing
from .Path import Path
from typing import overload

loc: _loc

class _Path:
    def __init__(self, arg0: object) -> None:
        """__init__(self: philh_myftp_biz.pc.Path.lib._Path, arg0: object) -> None"""
    @staticmethod
    def _parse(arg0: object) -> str:
        """_parse(arg0: object) -> str"""
    def _pybind11_conduit_v1_(self, *args, **kwargs): ...
    @overload
    def seg(self, i: typing.SupportsInt | typing.SupportsIndex = ...) -> str:
        """seg(self: philh_myftp_biz.pc.Path.lib._Path, i: typing.SupportsInt | typing.SupportsIndex = -1) -> str

        seg(self, i: int = -1) -> str
        --

        Returns segment of path split by '/'
        (Ignores last slash)
        """
    @overload
    def seg(self, i: int = ...) -> str:
        """seg(self: philh_myftp_biz.pc.Path.lib._Path, i: typing.SupportsInt | typing.SupportsIndex = -1) -> str

        seg(self, i: int = -1) -> str
        --

        Returns segment of path split by '/'
        (Ignores last slash)
        """
    def __fspath__(self) -> str:
        """__fspath__(self: philh_myftp_biz.pc.Path.lib._Path) -> str"""
    @property
    def exists(self) -> bool:
        """(arg0: philh_myftp_biz.pc.Path.lib._Path) -> bool"""
    @property
    def ext(self) -> str:
        """(arg0: philh_myftp_biz.pc.Path.lib._Path) -> str"""
    @property
    def is_dir(self) -> bool:
        """(arg0: philh_myftp_biz.pc.Path.lib._Path) -> bool"""
    @property
    def is_file(self) -> bool:
        """(arg0: philh_myftp_biz.pc.Path.lib._Path) -> bool"""
    @property
    def name(self) -> str:
        """(arg0: philh_myftp_biz.pc.Path.lib._Path) -> str"""
    @property
    def path(self) -> str:
        """(self: philh_myftp_biz.pc.Path.lib._Path) -> str"""
    @property
    def size(self) -> int | None:
        """(arg0: philh_myftp_biz.pc.Path.lib._Path) -> int | None"""
    @property
    def wpath(self) -> str:
        """(self: philh_myftp_biz.pc.Path.lib._Path) -> str"""

class _loc:
    def __init__(self) -> None:
        """__init__(self: philh_myftp_biz.pc.Path.lib._loc) -> None"""
    def _pybind11_conduit_v1_(self, *args, **kwargs): ...
    @property
    def cache(self) -> Path:
        """(arg0: philh_myftp_biz.pc.Path.lib._loc) -> Path"""
    @property
    def script(self) -> Path:
        """(arg0: philh_myftp_biz.pc.Path.lib._loc) -> Path"""
    @property
    def temp(self) -> Path:
        """(arg0: philh_myftp_biz.pc.Path.lib._loc) -> Path"""
