PickleErrors: tuple

def decode(value: str) -> object:
    """decode(value: str) -> object

    Convert hexadecimal string back into original value
    """
def encode(value: object) -> str:
    """encode(value: object) -> str

    Convert any pickleable object into a string
    """
def valid(string: str) -> bool:
    """valid(string: str) -> bool

    Check if string is a valid hexadecimal dump layout
    """
