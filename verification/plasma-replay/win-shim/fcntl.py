"""Windows stand-in for fcntl, used only by the Plasma Erdős 699 replay.

The Plasma scripts take an exclusive flock while building a shared cache file.
The replay runs its workers serially in one process (see sitecustomize.py), so
the lock has no competitor and is a no-op here.
"""
LOCK_SH, LOCK_EX, LOCK_NB, LOCK_UN = 1, 2, 4, 8


def flock(fd, operation):
    return None


def lockf(fd, cmd, *args):
    return None
