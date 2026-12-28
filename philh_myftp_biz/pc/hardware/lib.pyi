import enum
import typing
from typing import Callable, ClassVar

class Device:
    def __init__(self) -> None:
        """__init__(self: philh_myftp_biz.pc.hardware.lib.Device) -> None"""
    def _powershell(self, *args, **kwargs):
        """_powershell(self: philh_myftp_biz.pc.hardware.lib.Device, arg0: str) -> nlohmann::json_abi_v3_12_0::basic_json<std::map,std::vector,std::basic_string<char,std::char_traits<char>,std::allocator<char> >,bool,__int64,unsigned __int64,double,std::allocator,nlohmann::json_abi_v3_12_0::adl_serializer,std::vector<unsigned char,std::allocator<unsigned char> >,void>"""
    def _pybind11_conduit_v1_(self, *args, **kwargs): ...
    @staticmethod
    def search() -> list[Device]:
        """search() -> list[philh_myftp_biz.pc.hardware.lib.Device]"""
    @property
    def Connected(self) -> bool:
        """(arg0: philh_myftp_biz.pc.hardware.lib.Device) -> bool"""
    @property
    def FriendlyName(self) -> str:
        """(arg0: philh_myftp_biz.pc.hardware.lib.Device) -> str"""
    @property
    def HealthStatus(self) -> HealthStatus:
        """(arg0: philh_myftp_biz.pc.hardware.lib.Device) -> HealthStatus"""
    @property
    def ID(self) -> int:
        """(arg0: philh_myftp_biz.pc.hardware.lib.Device) -> int"""
    @property
    def Link(self) -> str:
        """(arg0: philh_myftp_biz.pc.hardware.lib.Device) -> str"""
    @property
    def Name(self) -> str:
        """(arg0: philh_myftp_biz.pc.hardware.lib.Device) -> str"""
    @property
    def Temperature(self) -> float | None:
        """(arg0: philh_myftp_biz.pc.hardware.lib.Device) -> float | None"""

class HardDrive(Device):
    FriendlyName: str
    HealthStatus: HealthStatus
    def __init__(self, Tower: str, Conn: str, Slot: typing.SupportsInt | typing.SupportsIndex, SN: str) -> None:
        """__init__(self: philh_myftp_biz.pc.hardware.lib.HardDrive, Tower: str, Conn: str, Slot: typing.SupportsInt | typing.SupportsIndex, SN: str) -> None"""
    def _pybind11_conduit_v1_(self, *args, **kwargs): ...
    @staticmethod
    def search() -> list[HardDrive]:
        """search() -> list[philh_myftp_biz.pc.hardware.lib.HardDrive]"""
    @property
    def Conn(self) -> str:
        """(self: philh_myftp_biz.pc.hardware.lib.HardDrive) -> str"""
    @property
    def Index(self) -> int:
        """(arg0: philh_myftp_biz.pc.hardware.lib.HardDrive) -> int"""
    @property
    def SN(self) -> str:
        """(self: philh_myftp_biz.pc.hardware.lib.HardDrive) -> str"""
    @property
    def Slot(self) -> int:
        """(self: philh_myftp_biz.pc.hardware.lib.HardDrive) -> int"""
    @property
    def Tower(self) -> str:
        """(self: philh_myftp_biz.pc.hardware.lib.HardDrive) -> str"""

class HealthStatus(enum.IntEnum):
    __new__: ClassVar[Callable] = ...
    HEALTHY: ClassVar[HealthStatus] = ...
    MISSING: ClassVar[HealthStatus] = ...
    NOTGOOD: ClassVar[HealthStatus] = ...
    RUNNING: ClassVar[HealthStatus] = ...
    STOPPED: ClassVar[HealthStatus] = ...
    UNKNOWN: ClassVar[HealthStatus] = ...
    WARNING: ClassVar[HealthStatus] = ...
    _generate_next_value_: ClassVar[Callable] = ...
    _member_map_: ClassVar[dict] = ...
    _member_names_: ClassVar[list] = ...
    _member_type_: ClassVar[type[int]] = ...
    _unhashable_values_: ClassVar[list] = ...
    _use_args_: ClassVar[bool] = ...
    _value2member_map_: ClassVar[dict] = ...
    __pybind11_native_enum__: ClassVar[PyCapsule] = ...
    @classmethod
    def _new_member_(cls, *args, **kwargs):
        """Create and return a new object.  See help(type) for accurate signature."""
    def _value_repr_(self, *args, **kwargs):
        """Return repr(self)."""
    def __format__(self, *args, **kwargs) -> str:
        """Convert to a string according to format_spec."""

class PCIeCard(Device):
    def __init__(self, VendorID: typing.SupportsInt | typing.SupportsIndex, DeviceID: typing.SupportsInt | typing.SupportsIndex, Slot: typing.SupportsInt | typing.SupportsIndex, Lanes: typing.SupportsInt | typing.SupportsIndex = ...) -> None:
        """__init__(self: philh_myftp_biz.pc.hardware.lib.PCIeCard, VendorID: typing.SupportsInt | typing.SupportsIndex, DeviceID: typing.SupportsInt | typing.SupportsIndex, Slot: typing.SupportsInt | typing.SupportsIndex, Lanes: typing.SupportsInt | typing.SupportsIndex = 0) -> None"""
    def _pybind11_conduit_v1_(self, *args, **kwargs): ...
    @staticmethod
    def search() -> list[PCIeCard]:
        """search() -> list[philh_myftp_biz.pc.hardware.lib.PCIeCard]"""
    @property
    def DeviceID(self) -> int:
        """(self: philh_myftp_biz.pc.hardware.lib.PCIeCard) -> int"""
    @property
    def Lanes(self) -> int:
        """(self: philh_myftp_biz.pc.hardware.lib.PCIeCard) -> int"""
    @property
    def Slot(self) -> int:
        """(self: philh_myftp_biz.pc.hardware.lib.PCIeCard) -> int"""
    @property
    def VendorID(self) -> int:
        """(self: philh_myftp_biz.pc.hardware.lib.PCIeCard) -> int"""

class Tower(Device):
    HardDrives: list[HardDrive]
    def __init__(self, arg0: str) -> None:
        """__init__(self: philh_myftp_biz.pc.hardware.lib.Tower, arg0: str) -> None"""
    def _pybind11_conduit_v1_(self, *args, **kwargs): ...
    @property
    def Tower(self) -> str:
        """(self: philh_myftp_biz.pc.hardware.lib.Tower) -> str"""

class VirtualDisk(Device):
    Connected: bool
    def __init__(self, Name: str, Mount: str) -> None:
        """__init__(self: philh_myftp_biz.pc.hardware.lib.VirtualDisk, Name: str, Mount: str) -> None"""
    def Repair(self) -> None:
        """Repair(self: philh_myftp_biz.pc.hardware.lib.VirtualDisk) -> None"""
    def _pybind11_conduit_v1_(self, *args, **kwargs): ...
    @property
    def Mount(self) -> str:
        """(self: philh_myftp_biz.pc.hardware.lib.VirtualDisk) -> str"""
