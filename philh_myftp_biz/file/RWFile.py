# Copyright (c) 2026 Phil Hunt

from functools import cached_property
from typing import TYPE_CHECKING, Any
from dataclasses import dataclass

if TYPE_CHECKING:
    from ..pc import Path

__all__ = [
    "TXT",
    "XML",
    "PKL",
    "JSON",
    "INI",
    "YAML",
    "CSV",
    "TOML",
]

@dataclass
class TXT:
    """.TXT File"""
    
    path: 'Path'

    def read(self) -> str:
        """Read data from the file"""
        with self.r as f:
            return f.read()
    
    def save(self, data:str) -> None:
        """Save data to the file"""
        with self.w as f:
            f.write(str(data))

    def read_or(self, default:Any):
        try:
            return self.read()
        except FileNotFoundError:
            return default

    @property
    def r(self):
        return self.path.open('r')

    @property
    def rb(self):
        return self.path.open('rb')

    @property
    def w(self):
        return self.path.open('w')

    @property
    def wb(self):
        return self.path.open('wb')
        
    @cached_property
    def Dict(self):
        from ..json import Dict
        return Dict(self.read_or({}), self)
    
    @cached_property
    def List(self):
        from ..json import List
        return List(self.read_or([]), self)

class XML[K,V](TXT):
    """.XML File"""

    def read(self) -> dict[K,V]:
        from xmltodict import parse
        return parse( super().read() ) # pyright: ignore[reportReturnType]

    def save(self, data:dict[K,V]) -> None:
        from xmltodict import unparse
        super().save(
            unparse(data, pretty=True)
        )

class PKL[T](TXT):
    """.PKL File"""

    def read(self) -> T:
        from dill import load        
        with self.rb as f:
            return load(f)

    def save(self, value:T) -> None:
        from dill import dump        
        with self.wb as f:
            dump(file=f, obj=value)

@dataclass
class JSON[T](TXT):
    """.JSON File"""

    indent: int = 3

    def read(self) -> T:
        from json import load
        with self.r as f:
            return load(f)

    def save(self, data:T) -> None:
        from json import dump
        with self.w as f:
            dump(data, f, indent=self.indent)

class INI[K,V](TXT):
    """.INI/.PROPERTIES File"""

    def read(self) -> dict[K,V]:
        from configobj import ConfigObj
        obj = ConfigObj( str(self.path) )
        return obj.dict()
    
    def save(self, data: dict[K, V]) -> None:
        from configobj import ConfigObj
        obj = ConfigObj(data)
        obj.filename = str(self.path)
        obj.write()

class YAML[K, V](TXT):
    """.YML/.YAML File"""
    
    def read(self) -> dict[K,V]:
        from yaml import safe_load
        with self.r as f:
            return safe_load(f) or {}
    
    def save(self, data:dict[K,V]) -> None:
        from yaml import dump
        with self.w as f:
            dump(
                data, f,
                default_flow_style = False,
                sort_keys = False
            )

class CSV(TXT):
    """.CSV File"""

    def read(self) -> list[list[str]]:
        from csv import reader
        with self.path.open('r', newline='') as f:
            return list(reader(f))

    def save(self, data:list[list[str]]) -> None:
        from csv import writer
        with self.path.open('w', newline='') as f:
            writer(f).writerows(data)

@dataclass
class TOML[K,V](TXT):
    """.TOML File"""

    indent: int = 2

    def read(self) -> dict[K,V]:
        from toml import load
        with self.r as f:
            return load(f)  # pyright: ignore[reportReturnType]
        
    def save(self, data:dict[K,V]) -> None:
        from tomli_w import dump
        with self.wb as f:
            dump(data, f, indent=self.indent)

