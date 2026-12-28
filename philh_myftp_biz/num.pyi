import typing

def clamp(x: typing.SupportsFloat | typing.SupportsIndex, MIN: typing.SupportsFloat | typing.SupportsIndex, MAX: typing.SupportsFloat | typing.SupportsIndex) -> float:
    """clamp(x: typing.SupportsFloat | typing.SupportsIndex, MIN: typing.SupportsFloat | typing.SupportsIndex, MAX: typing.SupportsFloat | typing.SupportsIndex) -> float

    Clamp a number to a range.
    """
def digit(num: typing.SupportsInt | typing.SupportsIndex, i: typing.SupportsInt | typing.SupportsIndex) -> int:
    """digit(num: typing.SupportsInt | typing.SupportsIndex, i: typing.SupportsInt | typing.SupportsIndex) -> int

    Get digit from number by index.
    """
def is_float(num: object) -> bool:
    """is_float(num: object) -> bool

    Check if a number is a valid float.
    """
def is_int(num: object) -> bool:
    """is_int(num: object) -> bool

    Check if number is a valid integer.
    """
def is_num(num: object) -> bool:
    """is_num(num: object) -> bool

    Check if number is a valid integer or float.
    """
def is_prime(num: object) -> bool:
    """is_prime(num: object) -> bool

    Check if a number is a prime number.
    """
def nearest_multiple(x: typing.SupportsFloat | typing.SupportsIndex, multiple_of: typing.SupportsInt | typing.SupportsIndex) -> int:
    """nearest_multiple(x: typing.SupportsFloat | typing.SupportsIndex, multiple_of: typing.SupportsInt | typing.SupportsIndex) -> int

    Snap x to the nearest multiple of a number.
    """
def nlen(num: object) -> int:
    """nlen(num: object) -> int

    Returns num if it is a number, otherwise returns its length.
    """
