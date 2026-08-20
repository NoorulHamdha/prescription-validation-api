import time
from contextlib import contextmanager


@contextmanager
def timer_ms():
    """
    Usage:
        with timer_ms() as t:
            do_something()
        print(t["elapsed_ms"])
    """
    result = {}
    start = time.perf_counter()
    try:
        yield result
    finally:
        result["elapsed_ms"] = round((time.perf_counter() - start) * 1000, 2)
