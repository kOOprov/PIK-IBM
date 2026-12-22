import math

from lab_python_oop.function import Function


class Sinh(Function):
    name = "Гиперболический синус"
    formula = "sinh(x)"

    def value(self, x):
        return math.sinh(x)

    def derivative(self):
        from lab_python_oop.cosh import Cosh
        return Cosh()

    @classmethod
    def get_name(cls):
        return cls.name

    def __repr__(self):
        return "{}: f(x) = {}".format(self.get_name(), self.formula)
