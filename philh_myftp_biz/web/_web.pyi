import typing

IP: _IP

class FirewallException:
    def __init__(self, name: str) -> None:
        """__init__(self: philh_myftp_biz.web._web.FirewallException, name: str) -> None"""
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
    @property
    def LAN(self) -> str:
        """(arg0: philh_myftp_biz.web._web._IP) -> str"""
    @property
    def WAN(self) -> str:
        """(arg0: philh_myftp_biz.web._web._IP) -> str"""
