# Copyright (c) 2026 Phil Hunt

from os import environ

__all__ = []

if not environ.get('STUBGEN'):
    from logger2 import setup
    setup()

