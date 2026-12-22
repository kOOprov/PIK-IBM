import sys
import math


def solve(a, b, c):
    d = b * b - 4 * a * c
    print('Дискриминант:', d)
    if d < 0:
        print('Нет корней')
        return
    t1 = (-b + math.sqrt(d)) / (2 * a)
    t2 = (-b - math.sqrt(d)) / (2 * a)
    if t1 < 0 and t2 < 0:
        print('Нет корней')
    if t1 >= 0:
        print('x =', math.sqrt(t1), -math.sqrt(t1))
    if t2 >= 0 and d > 0:
        print('x =', math.sqrt(t2), -math.sqrt(t2))


def is_number(s):
    return s.replace('-', '', 1).replace('.', '', 1).isdigit()


if len(sys.argv) == 4:
    a = sys.argv[1]
    b = sys.argv[2]
    c = sys.argv[3]
else:
    a = input('A = ')
    b = input('B = ')
    c = input('C = ')

while not is_number(a):
    a = input('A — не число, введите снова: ')
while not is_number(b):
    b = input('B — не число, введите снова: ')
while not is_number(c):
    c = input('C — не число, введите снова: ')

a = float(a)
b = float(b)
c = float(c)
solve(a, b, c)