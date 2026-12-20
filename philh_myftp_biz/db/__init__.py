# Copyright (c) 2026 Phil Hunt

__all__ = [
    "Key",
    "Ring",
    "Size",
    "MIMETYPES",
    "Color",
]

from .keyring import Key, Ring
from .color import Color
from . import Size

#========================================================

MIMETYPES: dict[str, str]

def __getattr__(attr:str):
    from logger2 import VERBOSE
    from ..web.url import URL

    if attr == 'MIMETYPES':
        try:
            VERBOSE.pause()
            return URL(
                'https://raw.githubusercontent.com/MineFartS/FileTypes/refs/heads/master/compiled.json',
                max_age = 259200 # 3 days
            ).json
        finally:
            VERBOSE.resume()

    raise AttributeError(f"module '{__name__}' has no attribute '{attr}'")

#========================================================

