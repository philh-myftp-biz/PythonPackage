# Copyright (c) 2026 Phil Hunt

from typing import TYPE_CHECKING, Generator
from ...array import SortFunc, FilterFunc
from qbittorrentapi.client import Client
from ...functools import singleton
from logger2 import Log

if TYPE_CHECKING:
    from .torrent import Torrent

__all__ = [
    "qBitTorrent"
]

@singleton
class qBitTorrent(Client):

    @Log.on_call
    def connect(self,
        host: str,
        username: str,
        password: str,
        port: int = 8080,
        timeout: int = 3600 # 1 hour
    ) -> None:
        from qbittorrentapi.exceptions import LoginFailed, Forbidden403Error, APIConnectionError
        from ..session import RetryStrat
        from ...time import Timeout
        from random import randint

        infretry = RetryStrat(
            total = None,
            connect = None,
            read = None,
            status = None,
            status_forcelist = None
        )

        super().__init__(
            host, port, username, password,
            VERIFY_WEBUI_CERTIFICATE = False,
            HTTPADAPTER_ARGS = {'max_retries': infretry}
        )

        self._timeout = lambda: Timeout(timeout)

        try:

            self.torrents_info()

            self.app_setPreferences({
                'listen_port': randint(a=10000, b=60000)
            })

        except (LoginFailed, Forbidden403Error, APIConnectionError) as e:
            raise ConnectionError from e

    @Log.on_call
    def clear(self,
        rm_files: bool = True,
        func: FilterFunc['Torrent'] = lambda t: True
    ) -> None:
        for torrent in filter(func, self.queue):
            torrent.stop(rm_files)

    @Log.on_call
    def sort(self,
        func: SortFunc['Torrent']
    ) -> None:
        for t in reversed(sorted(self.queue, key=func)):
            t.raw.top_priority()

    @property
    @Log.on_call
    def queue(self) -> Generator['Torrent', None, None]:
        from .torrent import Torrent
        for t in self.torrents_info():
            yield Torrent(hash=t.hash)

