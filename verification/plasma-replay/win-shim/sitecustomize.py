"""Windows shim for the Plasma Erdős 699 replay.

Windows has no 'fork' start method. The Plasma drivers fill module globals
(for example the prime-log cache) before creating a fork pool, and spawned
workers would not inherit them. Requests for a 'fork' context therefore get a
serial pool: imap_unordered and map run each job in this process, in order.
The computation of each job is unchanged; only the scheduling differs.
"""
import multiprocessing as _mp
import sys as _sys

if _sys.platform == "win32":
    _orig_get_context = _mp.get_context

    class _SerialPool:
        def __init__(self, processes=None, *args, **kwargs):
            self.processes = processes

        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

        def imap_unordered(self, func, iterable, chunksize=1):
            return map(func, iterable)

        def imap(self, func, iterable, chunksize=1):
            return map(func, iterable)

        def map(self, func, iterable, chunksize=None):
            return list(map(func, iterable))

        def close(self):
            pass

        def join(self):
            pass

        def terminate(self):
            pass

    class _SerialContext:
        def Pool(self, processes=None, *args, **kwargs):
            return _SerialPool(processes)

    def get_context(method=None):
        if method == "fork":
            return _SerialContext()
        return _orig_get_context(method)

    _mp.get_context = get_context
