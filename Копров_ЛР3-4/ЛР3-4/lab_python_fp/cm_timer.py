import time
from contextlib import contextmanager


# Реализация на основе класса
class cm_timer_1:
    def __enter__(self):
        self.start = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f'time: {time.time() - self.start}')


# Реализация с использованием contextlib
@contextmanager
def cm_timer_2():
    start = time.time()
    try:
        yield
    finally:
        print(f'time: {time.time() - start}')


if __name__ == '__main__':
    with cm_timer_1():
        time.sleep(1.5)

    with cm_timer_2():
        time.sleep(1.5)
