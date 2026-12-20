# Copyright (c) 2026 Phil Hunt

from enum import StrEnum

__all__ = ["Color"]

class Color(StrEnum):
    r"""
    COLOR CONVERSION TABLE

    EXAMPLE:
    Color.RED -> '\033[31m'
    """
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    DEFAULT = '\033[0m'
    BOLD = '\033[1m'
    GRAY = '\033[90m'

