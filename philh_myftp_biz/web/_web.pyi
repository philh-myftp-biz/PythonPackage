import typing

IP: _IP

class FirewallException:
    def __init__(self, name: str) -> None:
        """__init__(self: philh_myftp_biz.web._web.FirewallException, name: str) -> None"""
    def _pybind11_conduit_v1_(self, *args, **kwargs): ...
    def delete(self) -> None:
        """delete(self: philh_myftp_biz.web._web.FirewallException) -> None"""
    def set(self, port: typing.SupportsInt | typing.SupportsIndex, dir: str = ...) -> None:
        """set(self: philh_myftp_biz.web._web.FirewallException, port: typing.SupportsInt | typing.SupportsIndex, dir: str = 'in') -> None"""
    @property
    def exists(self) -> bool:
        """(arg0: philh_myftp_biz.web._web.FirewallException) -> bool"""

class _IP:
    def __init__(self, *args, **kwargs) -> None:
        """Initialize self.  See help(type(self)) for accurate signature."""
    def _pybind11_conduit_v1_(self, *args, **kwargs): ...
    @property
    def LAN(self) -> str:
        """(arg0: philh_myftp_biz.web._web._IP) -> str"""
    @property
    def WAN(self) -> str:
        """(arg0: philh_myftp_biz.web._web._IP) -> str"""
