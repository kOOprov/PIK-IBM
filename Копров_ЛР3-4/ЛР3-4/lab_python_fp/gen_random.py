import random


def gen_random(num_count, begin, end):
    if begin > end or num_count < 0:
        raise ValueError('Проверьте диапазон и количество')
    for _ in range(num_count):
        yield random.randint(begin, end)


if __name__ == '__main__':
    print(list(gen_random(5, 1, 3)))
    print(list(gen_random(5, 0, 10)))
