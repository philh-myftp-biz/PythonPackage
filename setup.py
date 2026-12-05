from advsetuptools import (
    cpp_lib, cpp_libs,
    update_submodule,
    cpp_ext,
    setup,
)

update_submodule('headers', force=True, remote=True)

cpp_libs += cpp_lib("headers/hook.py"),

setup(
    cpp_ext("philh_myftp_biz/pc/hardware.cpp"),
    cpp_ext("philh_myftp_biz/num.cpp"),
    cpp_ext("philh_myftp_biz/web/_web.cpp"),
    cpp_ext("philh_myftp_biz/time/_time.cpp"),
    cpp_ext("philh_myftp_biz/text/uio.cpp"),
    cpp_ext("philh_myftp_biz/text/hex.cpp"),
    cpp_ext("philh_myftp_biz/text/contains.cpp"),
    cpp_ext("philh_myftp_biz/pc/_pc.cpp"),
)

