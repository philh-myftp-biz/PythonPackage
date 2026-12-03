from fnmatch import fnmatch as like
from functools import cache
from os import environ

if not environ.get('STUBGEN'):
    from . import contains, hex
    from .regex import Pattern
    from .uio import UnconsumingIO

__all__ = [
    "like",
    "contains",
    "hex",
    "Pattern",
    "UnconsumingIO",
    "split",
    "int_stripper",
    "auto_convert",
    "random",
    "similarity",
    "abbr",
    "to_slice",
]

def split(
    value: str,
    sep: str = None
) -> list[str]:
    """
    Automatic String Splitter

    If sep is None, then shlex.split is used.
    If sep is defined, then str.split is used
    """
    import shlex
    
    # If a sep is declared
    if sep:
        # Split the value by sep
        return value.split(str(sep))
    else:
        # Automatically split the value using based on shell syntax
        return shlex.split(value)

# @dead-code-ignore
def int_stripper(string:str) -> None | int:
    """Remove all non-numerical characters from an alphanumeric string"""
    from ..num import is_int

    # Copy the string
    string = str(string)

    # Iter through all chaacters in the string
    for char in string:

        # If the character is not an integer
        if not is_int(char):

            # Remove the character from the string
            string = string.replace(char, '')

    # Output the string as an integer
    if len(string) > 0:
        return int(string)

@cache
def auto_convert(string:str) -> int | float | bool | dict | str:
    """
    Automatically convert string

    Input Types:
        - int
        - float
        - bool
        - hex (dill)
        - dict
        - str
    """

    from ..num import is_int, is_float
    from ..json import is_json, loads

    if is_int(string):
        return int(string)
    
    elif is_float(string):
        return float(string)
    
    elif string.lower() in ['true', 'false']:
        return bool(string)
    
    elif hex.valid(string):
        return hex.decode(string) # pyright: ignore[reportReturnType]
    
    elif is_json(string):
        return loads(string)
 
    else:
        return string

def random(length:int) -> str:
    """
    Get a string with random characters

    Ex: random(6) -> 'JAIOEN'
    """
    from random import choices
    from string import ascii_uppercase, digits

    return ''.join(choices(
        population = ascii_uppercase + digits,
        k = length
    ))

def similarity(
    a: str,
    b: str
) -> float:
    """
    Get the percentage of how similar two strings are

    Ex: similarity('hi', 'hi') -> 1.0
    """
    from difflib import SequenceMatcher

    if a == b:
        return 1

    return SequenceMatcher(None, str(a), str(b)).ratio()

@cache
def abbr(
    num: int,
    string: str,
    inclusive: bool = True,
    end: str = '...'
) -> str:
    
    # Copy the string
    string = str(string)

    if len(string) <= num:
        return string
    
    elif inclusive:
        return string[:num-len(end)] + end

    else:
        return string[:num] + end

@cache
def to_slice(string: str) -> list[slice]:
    """
    Parse a string into a list of slices or integers

    EXAMPLES:
    ```
    '.'    : [slice(0, None)]
    '7'    : [slice(7, 8)]
    '..3'  : [slice(0, 4)]
    '5..'  : [slice(5, None)]
    '3..5' : [slice(3, 6)]
    '1,3'  : [slice(1, 2), slice(3, 4)]
    ```
    """
    from itertools import chain
    from ..num import is_int

    if string == '.':
        return [slice(0, None)]

    elif is_int(string):
        return [slice(
            int(string),
            int(string) + 1
        )]

    elif ',' in string:
        slices: list[list[slice]] = [to_slice(p) for p in string.split(',')]
        return list(chain(*slices))

    elif string.startswith('..'):
        return [slice(
            0,
            int(string[2:]) + 1
        )]

    elif string.endswith('..'):
        return [slice(
            int(string[:-2]),
            None
        )]

    elif '..' in string:
        parts = string.split('..')
        return [slice(
            int(parts[0]),
            int(parts[1]) + 1
        )]

    else:
        return []

