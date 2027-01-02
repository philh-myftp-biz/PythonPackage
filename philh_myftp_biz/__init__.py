# Copyright (c) 2026 Phil Hunt

from typeguard import ForwardRefPolicy, install_import_hook, config
from os import environ

config.forward_ref_policy = ForwardRefPolicy.IGNORE

install_import_hook("philh_myftp_biz")

__all__ = []

if not environ.get('STUBGEN'):
    from logger2 import setup
    setup()

