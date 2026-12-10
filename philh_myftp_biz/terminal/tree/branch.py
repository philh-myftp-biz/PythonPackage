# Copyright (c) 2026 Phil Hunt

from inspect import isclass, isfunction, ismethod, isbuiltin, getmembers
from requests.structures import CaseInsensitiveDict as cdict

__all__ = [
    "get_branches",
]

def get_branches[T](cls:type[T], recurse:bool):

    items: cdict = cdict()

    inst: None|T = None

    for key, val in getmembers(cls):

        if key.startswith('_'): 
            pass

        elif isfunction(val) or isbuiltin(val):
            items[key] = val

        elif ismethod(val):
            if not inst:
                inst = cls()
            items[key] = getattr(inst, key)

        elif isclass(val):
            items[key] = get_branches(val, True) if recurse else val

    return items

