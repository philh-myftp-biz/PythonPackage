import typing

class Stopwatch:
    def __init__(self) -> None:
        """__init__(self: philh_myftp_biz.time._time.Stopwatch) -> None"""
    def _pybind11_conduit_v1_(self, *args, **kwargs): ...
    def start(self) -> Stopwatch:
        """start(self: philh_myftp_biz.time._time.Stopwatch) -> philh_myftp_biz.time._time.Stopwatch"""
    def stop(self) -> Stopwatch:
        """stop(self: philh_myftp_biz.time._time.Stopwatch) -> philh_myftp_biz.time._time.Stopwatch"""
    def __eq__(self, arg0: typing.SupportsFloat | typing.SupportsIndex) -> bool:
        """__eq__(self: philh_myftp_biz.time._time.Stopwatch, arg0: typing.SupportsFloat | typing.SupportsIndex) -> bool"""
    def __float__(self) -> float:
        """__float__(self: philh_myftp_biz.time._time.Stopwatch) -> float"""
    def __ge__(self, arg0: typing.SupportsFloat | typing.SupportsIndex) -> bool:
        """__ge__(self: philh_myftp_biz.time._time.Stopwatch, arg0: typing.SupportsFloat | typing.SupportsIndex) -> bool"""
    def __gt__(self, arg0: typing.SupportsFloat | typing.SupportsIndex) -> bool:
        """__gt__(self: philh_myftp_biz.time._time.Stopwatch, arg0: typing.SupportsFloat | typing.SupportsIndex) -> bool"""
    def __int__(self) -> int:
        """__int__(self: philh_myftp_biz.time._time.Stopwatch) -> int"""
    def __le__(self, arg0: typing.SupportsFloat | typing.SupportsIndex) -> bool:
        """__le__(self: philh_myftp_biz.time._time.Stopwatch, arg0: typing.SupportsFloat | typing.SupportsIndex) -> bool"""
    def __lt__(self, arg0: typing.SupportsFloat | typing.SupportsIndex) -> bool:
        """__lt__(self: philh_myftp_biz.time._time.Stopwatch, arg0: typing.SupportsFloat | typing.SupportsIndex) -> bool"""
    @property
    def elapsed(self) -> float:
        """(arg0: philh_myftp_biz.time._time.Stopwatch) -> float"""
    @property
    def running(self) -> bool:
        """(self: philh_myftp_biz.time._time.Stopwatch) -> bool"""

class TimeStamp:
    def __init__(self, stamp: typing.SupportsFloat | typing.SupportsIndex, tz: str = ...) -> None:
        """__init__(self: philh_myftp_biz.time._time.TimeStamp, stamp: typing.SupportsFloat | typing.SupportsIndex, tz: str = 'America/New_York') -> None"""
    def _pybind11_conduit_v1_(self, *args, **kwargs): ...
    def stamp(self, format: str = ...) -> object:
        """stamp(self: philh_myftp_biz.time._time.TimeStamp, format: str = '%Y-%m-%d %H:%M:%S') -> object"""
    def __eq__(self, arg0: object) -> bool:
        """__eq__(self: philh_myftp_biz.time._time.TimeStamp, arg0: object) -> bool"""
    def __float__(self) -> float:
        """__float__(self: philh_myftp_biz.time._time.TimeStamp) -> float"""
    def __gt__(self, arg0: object) -> bool:
        """__gt__(self: philh_myftp_biz.time._time.TimeStamp, arg0: object) -> bool"""
    def __int__(self) -> int:
        """__int__(self: philh_myftp_biz.time._time.TimeStamp) -> int"""
    def __lt__(self, arg0: object) -> bool:
        """__lt__(self: philh_myftp_biz.time._time.TimeStamp, arg0: object) -> bool"""
    @property
    def ISO(self) -> str:
        """(self: philh_myftp_biz.time._time.TimeStamp) -> str"""
    @property
    def centisecond(self) -> int:
        """(self: philh_myftp_biz.time._time.TimeStamp) -> int"""
    @property
    def day(self) -> int:
        """(self: philh_myftp_biz.time._time.TimeStamp) -> int"""
    @property
    def decisecond(self) -> int:
        """(self: philh_myftp_biz.time._time.TimeStamp) -> int"""
    @property
    def hour(self) -> int:
        """(self: philh_myftp_biz.time._time.TimeStamp) -> int"""
    @property
    def microsecond(self) -> int:
        """(self: philh_myftp_biz.time._time.TimeStamp) -> int"""
    @property
    def millisecond(self) -> int:
        """(self: philh_myftp_biz.time._time.TimeStamp) -> int"""
    @property
    def minute(self) -> int:
        """(self: philh_myftp_biz.time._time.TimeStamp) -> int"""
    @property
    def month(self) -> int:
        """(self: philh_myftp_biz.time._time.TimeStamp) -> int"""
    @property
    def second(self) -> int:
        """(self: philh_myftp_biz.time._time.TimeStamp) -> int"""
    @property
    def unix(self) -> float:
        """(self: philh_myftp_biz.time._time.TimeStamp) -> float"""
    @property
    def year(self) -> int:
        """(self: philh_myftp_biz.time._time.TimeStamp) -> int"""

class Timeout(Stopwatch):
    def __init__(self, timeout: typing.SupportsInt | typing.SupportsIndex) -> None:
        """__init__(self: philh_myftp_biz.time._time.Timeout, timeout: typing.SupportsInt | typing.SupportsIndex) -> None"""
    def _pybind11_conduit_v1_(self, *args, **kwargs): ...
    def check(self) -> None:
        """check(self: philh_myftp_biz.time._time.Timeout) -> None"""
    @property
    def timed_out(self) -> bool:
        """(arg0: philh_myftp_biz.time._time.Timeout) -> bool"""
