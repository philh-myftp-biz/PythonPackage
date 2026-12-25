# Copyright (c) 2026 Phil Hunt

from advsetuptools import (
    update_submodule,
    cpp_lib,
    cpp_ext,
    setup,
)

update_submodule('headers', force=True)

headers = cpp_lib("headers/hook.py")

setup(
    cpp_exts = [
        cpp_ext("philh_myftp_biz/pc/hardware/lib.cpp", headers),
        cpp_ext("philh_myftp_biz/num.cpp", headers),
        cpp_ext("philh_myftp_biz/web/_web.cpp", headers),
        cpp_ext("philh_myftp_biz/time/_time.cpp", headers),
        cpp_ext("philh_myftp_biz/text/uio.cpp", headers),
        cpp_ext("philh_myftp_biz/text/hex/lib.cpp", headers),
        cpp_ext("philh_myftp_biz/text/contains.cpp", headers),
        cpp_ext("philh_myftp_biz/pc/Path/lib.cpp", headers),
        cpp_ext("philh_myftp_biz/db/keyring/lib.cpp", headers),
    ],
)

