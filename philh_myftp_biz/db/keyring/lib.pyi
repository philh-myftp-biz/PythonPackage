class Key:
    def __init__(self, *args, **kwargs) -> None:
        """Initialize self.  See help(type(self)) for accurate signature."""
    def _pybind11_conduit_v1_(self, *args, **kwargs): ...
    def delete(self) -> None:
        """delete(self: philh_myftp_biz.db.keyring.lib.Key) -> None"""
    def read(self, *args, **kwargs):
        """read(self: philh_myftp_biz.db.keyring.lib.Key) -> std::optional<object>"""
    def save(self, arg0: object) -> None:
        """save(self: philh_myftp_biz.db.keyring.lib.Key, arg0: object) -> None"""
    @property
    def exists(self) -> bool:
        """(arg0: philh_myftp_biz.db.keyring.lib.Key) -> bool"""
    @property
    def name(self) -> str:
        """(self: philh_myftp_biz.db.keyring.lib.Key) -> str"""
    @property
    def ring(self) -> Ring:
        """(self: philh_myftp_biz.db.keyring.lib.Key) -> philh_myftp_biz.db.keyring.lib.Ring"""

class Ring:
    def __init__(self, name: str) -> None:
        """__init__(self: philh_myftp_biz.db.keyring.lib.Ring, name: str) -> None"""
    def Key(self, arg0: str) -> Key:
        """Key(self: philh_myftp_biz.db.keyring.lib.Ring, arg0: str) -> Key"""
    def _pybind11_conduit_v1_(self, *args, **kwargs): ...
    def __getitem__(self, arg0: str) -> Key:
        """__getitem__(self: philh_myftp_biz.db.keyring.lib.Ring, arg0: str) -> Key"""
    @property
    def name(self) -> str:
        """(self: philh_myftp_biz.db.keyring.lib.Ring) -> str"""
