class Key:
    def __init__(self, *args, **kwargs) -> None:
        """Initialize self.  See help(type(self)) for accurate signature."""
    def delete(self) -> None:
        """delete(self: philh_myftp_biz.db.keyring.lib.Key) -> None"""
    def read(self) -> object | None:
        """read(self: philh_myftp_biz.db.keyring.lib.Key) -> object | None"""
    def save(self, arg0: object) -> None:
        """save(self: philh_myftp_biz.db.keyring.lib.Key, arg0: object) -> None"""
    @staticmethod
    def __class_getitem__(arg0: object) -> object:
        """__class_getitem__(arg0: object) -> object"""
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
    @staticmethod
    def __class_getitem__(arg0: object) -> object:
        """__class_getitem__(arg0: object) -> object"""
    def __getitem__(self, arg0: str) -> Key:
        """__getitem__(self: philh_myftp_biz.db.keyring.lib.Ring, arg0: str) -> Key"""
    @property
    def name(self) -> str:
        """(self: philh_myftp_biz.db.keyring.lib.Ring) -> str"""
