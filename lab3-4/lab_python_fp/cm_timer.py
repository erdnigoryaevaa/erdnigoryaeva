"""Измерение времени блока двумя способами."""

from contextlib import contextmanager
from time import perf_counter, sleep


class cm_timer_1:
    def __enter__(self):
        self._started = perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print(f"time: {perf_counter() - self._started:.4f}")


@contextmanager
def cm_timer_2():
    started = perf_counter()
    try:
        yield
    finally:
        print(f"time: {perf_counter() - started:.4f}")


if __name__ == "__main__":
    for timer in (cm_timer_1, cm_timer_2):
        with timer():
            sleep(0.1)
