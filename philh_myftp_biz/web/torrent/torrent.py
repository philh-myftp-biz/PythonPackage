# Copyright (c) 2026 Phil Hunt

from qbittorrentapi.exceptions import NotFound404Error as TorrentNotFoundError
from ...functools.cache.prop import cached_property
from ...functools.tenacity import fallback
from typing import TYPE_CHECKING, Literal
from .qbit import qBitTorrent as qbit
from ...time._time import TimeStamp
from .file import TorrentFile
from logger2 import Log

if TYPE_CHECKING:
    from qbittorrentapi import TorrentDictionary
    from ...pc.Path import Path

__all__ = [
    "TorrentNotFoundError",
    "Torrent",
]

class Torrent:

    def __init__(self, **kwargs) -> None:
        self.__dict__ |= kwargs

    size: str = ""
    url : str = ""
    file: 'None|Path' = None
    uploaded: None|TimeStamp = None
    type: None|Literal['Show', 'Movie', 'Episode'] = None

    #===================================================

    def __repr__(self) -> str:
        from ...functools import loc
        from ...text import abbr

        return f"<Torrent '{abbr(30, self.name)}' @{loc(self)}>"
    
    __str__ = __repr__

    def __format__(self, spec) -> str:
        return str(self).__format__(spec)
    
    #===================================================

    @cached_property
    def hash(self) -> None|str:
        from urllib.parse import urlparse, parse_qs
        from bencoding import bdecode, bencode
        from hashlib import sha1

        if self.file:
            tdict = bdecode(self.file.bytes)
            raw_tdict = bencode(tdict[b"info"])
            return sha1(raw_tdict).hexdigest().lower()
        
        XT: str = parse_qs(urlparse(self.url).query)['xt'][0]

        if XT.startswith('urn:btih:'): # v1
            return XT[len('urn:btih:'):].lower()
        elif XT.startswith('urn:btmh:'): # v2
            return XT[len('urn:btmh:'):].lower()

    @property
    def raw(self) -> 'TorrentDictionary':
        from ...text import similarity

        for torr in qbit.torrents_info():
            if similarity(self.hash, torr.hash) > .95:
                return torr

        raise TorrentNotFoundError(self)

    #===================================================

    @cached_property
    @Log.on_call
    def files(self) -> tuple[TorrentFile, ...]:

        to = qbit._timeout()

        self.raw.setForceStart(True)

        try:
            
            while len(self.raw.files) == 0:
                to.check()

            return tuple(TorrentFile(self, f.id) for f in self.raw.files)
        
        except (TimeoutError, TorrentNotFoundError):
            return ()

        finally: 
            if self.exists: self.raw.setForceStart(False)

    @property
    def enabled_files(self) -> tuple[TorrentFile, ...]:
        return tuple(filter(
            lambda f: f.enabled, 
            self.files
        ))

    #===================================================

    @cached_property
    @fallback((TorrentNotFoundError,), "")
    def name(self) -> str:
        return self.raw.name.strip('\n')

    @cached_property
    @fallback((TorrentNotFoundError,), -1)
    def seeders(self) -> int:
        return self.raw.num_complete
    
    @cached_property
    @fallback((TorrentNotFoundError,), -1)
    def leechers(self) -> int:
        return self.raw.num_incomplete

    @property
    def errored(self) -> bool:
        return self.raw.state_enum.is_errored
    
    @property
    def downloading(self) -> bool:
        return self.raw.state_enum.is_downloading

    @property
    def exists(self) -> bool:
        try:
            self.raw
            return True
        except TorrentNotFoundError:
            return False
    
    @cached_property
    def path(self) -> 'Path':
        from ...pc import Path
        return Path(self.raw.save_path)

    @property
    def finished(self) -> None | bool:
        state = self.raw.state_enum
        return (state.is_uploading or state.is_complete)

    #===================================================

    @Log.on_call
    def stop(self, rm_files:bool=True) -> None:
        if self.exists:
            self.raw.delete(delete_files=rm_files)

    @Log.on_call
    def start(self,
        stop_files: bool = False,
    ) -> bool:
        from logger2 import VERBOSE
        from time import sleep

        if self.exists:
            self.raw.recheck()
            return True
        elif self.file and self.file.exists:
            qbit.torrents_add(torrent_files=self.file.bytes)
        else:
            qbit.torrents_add(self.url)
        
        to = qbit._timeout()

        while not self.exists:
            if to.timed_out: return False
            sleep(.1)

        if stop_files:
            VERBOSE.pause()
            [f.stop() for f in self.files]
            VERBOSE.resume()

        return True

    #===================================================

    def __getstate__(self):
        return {
            'hash': self.hash,
            'size': self.size,
            'url': self.url,
            'name': self.name,
            'seeders': self.seeders,
            'leechers': self.leechers,
            'uploaded': self.uploaded and self.uploaded.unix,
            'file': self.file and self.file.path,
            'type': self.type
        }

    def __setstate__(self, state:dict):
        from ...pc.Path import Path
        if state['uploaded']:
            state['uploaded'] = TimeStamp(state['uploaded'])
        state['file'] = Path(state['file'])
        self.__dict__ |= state

    #===================================================

