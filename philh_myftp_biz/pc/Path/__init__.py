# Copyright (c) 2026 Phil Hunt

from typing import Literal, Generator, TYPE_CHECKING, Any
from functools import cached_property
from dataclasses import dataclass
from .lib import loc, _Path
from ... import file

if TYPE_CHECKING:
    from .helpers import _mtime, _cd

__all__ = [
    "loc",
    "Path",
    "PathPair",
]

#========================================================

class Path(_Path):
    
    def __enter__(self) -> None:
        self._with_cd = self.cd
        self._with_cd.open()

    def __exit__(self, *_) -> None:
        if hasattr(self, '_with_cd'):
            self._with_cd.back()
    
    def __init__(self, path:Any) -> None:
        from .helpers import _set_access, _mtime, _visibility
        
        super().__init__(path)

        self.set_access = _set_access(self)
        self.mtime = _mtime(self)
        self.visibility = _visibility(self)

    @property
    def ctime(self):
        from ...time import from_stamp
        from os import path

        stamp = path.getctime(self.path)

        return from_stamp(stamp)

    @cached_property
    def cd(self) -> '_cd':
        """Change the working directory to path"""
        from .helpers import _cd
        if self.is_file:
            return _cd(self.parent)
        else:
            return _cd(self)
    
    def is_child(self, parent:'Path') -> bool:
        """Check if this path is a child or descendant of a parent directory"""
        from pathlib import PurePosixPath

        p = PurePosixPath(parent.path)
        s = PurePosixPath(self.path)
        return s.is_relative_to(p)
        
    def is_parent(self, child:'Path') -> bool:
        """Check if this path is a parent or ancestor of a path"""
        return child.is_child(self)

    def related_to(self, path:'Path') -> bool:
        """Check if this path is related to another"""
        return any([
            self.is_parent(path),
            self.is_child(path),
            (self == path)
        ])
    
    def child(self, name:str) -> 'Path':
        
        if self.is_file:
            raise TypeError("Parent path cannot be a file")

        return self / name
    
    def __format__(self, spec:str) -> str:
        return f'{self.path:{spec}}'

    def __eq__(self, other:object) -> bool:
        o = self._parse(other)
        o = self._posix(o)
        return (self.path == o)
        
    def __truediv__(self, rhs: Any) -> 'Path':
        return Path(super().__truediv__(rhs))

    @property
    def fsize(self) -> str:
        from ...db import Size

        return Size.from_bytes(self.size, ndigits=2)

    @property
    def children(self) -> Generator['Path', None, None]:
        from os import scandir
        
        if self.is_file:
            raise TypeError('Cannot get children of a file')
        
        return (Path(p) for p in scandir(self.path))

    @property
    def descendants(self) -> Generator['Path', None, None]:
        from os.path import join
        from os import walk

        if self.is_file:
            raise TypeError('Cannot get children of a file')

        for root, dirs, files in walk(self.path):
            for name in dirs+files:
                yield Path(join(root, name))

    @cached_property
    def parent(self) -> 'Path':
        from pathlib import PurePosixPath
        return Path(PurePosixPath(self.path).parent)

    @property
    def is_empty(self) -> bool:
        """Recursively check if the current directory contains any files"""
        return not any(i.is_file for i in self.descendants)

    def sibling(self, item:str) -> 'Path':
        return self.parent.child(item)
    
    @cached_property
    def type(self) -> None | str:
        from ...db import MIMETYPES
        return MIMETYPES.get(self.ext)

    def clear(self) -> None:
        """Clear File Contents"""
        self.open('w').close()

    def delete(self) -> None:
        from logger2 import Log, VERBOSE

        if self.is_dir:
            from shutil import rmtree as delete
        else:
            from os import remove as delete

        if self.exists:

            VERBOSE.pause()
            self.set_access.full()
            VERBOSE.resume()

            Log.VERB(f'Deleting: {self}')

            delete(self.path)

    def rename(self, dst:Any) -> 'Path':
        from logger2 import Log
        from os import rename
        
        with self.parent.cd:

            dst = Path(dst)

            Log.VERB(f'Renaming:\nsrc={self}\ndst={dst}')

            if self != dst:

                dst.delete()

                rename(
                    src = self.path, 
                    dst = dst.path
                )

        return dst

    def copy(self, dst:'Path') -> None:
        from ...terminal import ProgressBar
        from .helpers import PathPair
        from logger2 import Log
        from .. import relscan

        files: list[PathPair] = []

        try:

            # If the source is a directory
            if self.is_dir:
                files = relscan(self, dst)

            # If the source is file and destination is folder 
            elif dst.is_dir:
                files = [PathPair(
                    src = self, 
                    dst = dst.child(self.seg())
                )]
                
            # If both the source and destination are files
            else:
                files = [PathPair(
                    src = self, 
                    dst = dst
                )]

            pbar = ProgressBar(
                total = sum(f.src.size for f in files), 
                label = "Copying Files",
                mode  = 'FSTREAM',
                verbose = True
            )

            # Iter through source and destination pairs
            for file in files:

                Log.VERB(
                    'Copying File\n'+ \
                    f'{file.src=}\n'+ \
                    f'{file.dst=}'
                )

                # Create the parent folder of the destination file
                file.dst.parent.mkdir()

                file.src.set_access.full()
                file.dst.set_access.full()

                srcIO = file.src.open('rb')
                dstIO = file.dst.open('wb')

                for chunk in iter(lambda: srcIO.read(8192), b""):
                    pbar.step(chunk)
                    dstIO.write(chunk)

                srcIO.close()
                dstIO.close()

            pbar.stop()

        except:
            (f.dst.delete() for f in files)
            raise

    def move(self, dst:Any) -> None:
        self.copy(dst)
        self.delete()

    @property
    def in_use(self) -> bool:
        from os import rename

        if not self.exists:
            return False
        
        try:
            rename(self.path, self.path)
            return False
        except PermissionError:
            return True

    def open(self,
        mode: Literal['r', 'w', 'a', 'rb', 'wb', '+'] = 'r'
    ):

        if 'w' in mode:
            self.parent.mkdir()
            self.visibility.show()
        
        return open(
            file = self.path, 
            mode = mode,
            encoding = None if ('b' in mode) else 'utf-8'
        )

    def read(self, 
        mode: Literal['r', 'rb'] = 'r',
        n: int = -1,
    ):
        with self.open(mode) as f:
            return f.read(n=n)

    @property
    def text(self) -> str:
        with self.open('r') as f:
            return f.read()

    @property
    def bytes(self) -> bytes:
        with self.open('rb') as f:
            return f.read()
    
    def chunks(self, n:int=8192):
        with self.open("rb") as f:
            yield from iter(lambda: f.read(n=n), b"")

    @property
    def siblings(self):
        return [c for c in self.parent.children if c!=self]

    def __setitem__(self,
        key: Any, 
        value: Any
    ) -> None:
        from ...text import hex

        og_mtime = self.mtime.get()

        with open(f'{self}:{hex.encode(key)}', 'w') as store:
            store.write(hex.encode(value))

        _mtime(path=self).set(mtime=og_mtime)

    def __getitem__(self, key:Any) -> None:
        from ...text import hex
        try:
            with open(f'{self}:{hex.encode(key)}') as store:
                return hex.decode(store.read()) # pyright: ignore[reportReturnType]
        except OSError:
            pass

    def mkdir(self) -> None:
        from os import makedirs
        makedirs(
            name = (self.parent if self.is_file else self).path,
            exist_ok = True
        )

    def link(self, link:'Path') -> None:
        from os import link as _link

        if link.exists:
            link.delete()

        link.parent.mkdir()

        _link(str(self), str(link))

    @property
    def hash(self) -> None | str:
        from hashlib import sha256

        if not self.exists or self.is_dir:
            return

        try:
        
            hasher = sha256()
            
            for chunk in self.chunks(8192):
                hasher.update(chunk)
            
            return hasher.hexdigest()
        
        except OSError:
            pass
    
    def with_ext(self, ext:str):
        return self.sibling(self.name+'.'+ext)
    
    def clear_exif(self):
        # TODO Add Video/Audio parsing
        from logger2 import Log
                    
        Log.VERB(f'Clearing Exif Data: {self.path}')

        match self.type:

            case 'image':
                from PIL import Image
                try:
                    with Image.open(self.path) as img:
                        if img.getexif():
                            clean_img = Image.new(img.mode, img.size)
                            clean_img.putdata(img.getdata())
                            clean_img.save(self.path)
                except OSError:
                    Log.VERB(exc_info=True)

            case 'audio':
                from mutagen import File
                audio = File(self.path)
                if audio is not None and audio.tags:
                    audio.delete()
                    audio.save()

            case 'video':
                Log.FAIL(exc_info=NotImplementedError())

            case _:
                raise TypeError(f"'{self.type}' is not a valid type")

    #========================================================
    # File Parsers

    XML : file.XML
    PKL : file.PKL
    JSON: file.JSON
    INI : file.INI
    YAML: file.YAML
    TXT : file.TXT
    ZIP : file.ZIP
    CSV : file.CSV
    TOML: file.TOML

    def __getattr__(self, name:str):
        from typing import get_type_hints

        clazz: Any = get_type_hints(self.__class__).get(name)

        if clazz:
            return clazz(self)
        else:
            return super().__getattribute__(name)
        
    #========================================================

#========================================================

@dataclass
class PathPair:

    src: Path|Any
    dst: Path|Any

    def __setattr__(self, key:str, value:Any) -> None:
        self.__dict__[key] = Path(value)

#========================================================

