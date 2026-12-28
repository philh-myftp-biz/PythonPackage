from typing import overload

class UnconsumingIO:
    def __init__(self, stream: object) -> None:
        """__init__(self: philh_myftp_biz.text.uio.UnconsumingIO, stream: object) -> None"""
    def _pybind11_conduit_v1_(self, *args, **kwargs): ...
    def _read(self, size: object = ...) -> str:
        """_read(self: philh_myftp_biz.text.uio.UnconsumingIO, size: object = None) -> str"""
    def read(self, size: object = ...) -> str:
        """read(self: philh_myftp_biz.text.uio.UnconsumingIO, size: object = None) -> str"""
    @overload
    def write(self, arg0: str) -> None:
        """write(*args, **kwargs)
        Overloaded function.

        1. write(self: philh_myftp_biz.text.uio.UnconsumingIO, arg0: str) -> None

        2. write(self: philh_myftp_biz.text.uio.UnconsumingIO, arg0: bytes) -> None
        """
    @overload
    def write(self, arg0: bytes) -> None:
        """write(*args, **kwargs)
        Overloaded function.

        1. write(self: philh_myftp_biz.text.uio.UnconsumingIO, arg0: str) -> None

        2. write(self: philh_myftp_biz.text.uio.UnconsumingIO, arg0: bytes) -> None
        """
