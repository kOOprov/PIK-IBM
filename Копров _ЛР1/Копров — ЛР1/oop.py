import sys
import math


class Equation:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def solve(self):
        d = self.b * self.b - 4 * self.a * self.c
        print('Дискриминант:', d)
        if d < 0:
            print('Нет корней')
            return
        t1 = (-self.b + math.sqrt(d)) / (2 * self.a)
        t2 = (-self.b - math.sqrt(d)) / (2 * self.a)
        if t1 < 0 and t2 < 0:
            print('Нет корней')
        if t1 >= 0:
            print('x =', math.sqrt(t1), -math.sqrt(t1))
        if t2 >= 0 and d > 0:
            print('x =', math.sqrt(t2), -math.sqrt(t2))


def read_number(text):
    s = input(text)
    while not s.replace('-', '', 1).replace('.', '', 1).isdigit():
        s = input('Это не число, введите снова: ')
    return float(s)


if len(sys.argv) == 4:
    a = float(sys.argv[1])
    b = float(sys.argv[2])
    c = float(sys.argv[3])
else:
    a = read_number('A = ')
    b = read_number('B = ')
    c = read_number('C = ')
eq = Equation(a, b, c)
eq.solve()