"""Run the OpenTimestamps client on Windows.

python-bitcoinlib looks for an OpenSSL library under Unix names and crashes on
import when it finds none. Point it at the libcrypto DLL that ships with Python,
then hand over to the normal `ots` entry point. Arguments are passed through.
"""
import ctypes.util
import os
import sys

_find = ctypes.util.find_library
_crypto = os.path.join(os.path.dirname(sys.executable), "DLLs", "libcrypto-3.dll")


def _find_library(name):
    found = _find(name)
    if found is None and name in ("ssl", "ssl.35", "libeay32") and os.path.exists(_crypto):
        return _crypto
    return found


ctypes.util.find_library = _find_library

from otsclient.ots import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
