import math

from lab_python_oop.function import Function


class Cosh(Function):
    name = "Гиперболический косинус"
    formula = "cosh(x)"

    def value(self, x):
        return math.cosh(x)

    def derivative(self):
        from lab_python_oop.sinh import Sinh
        return Sinh()

    @classmethod
    def get_name(cls):
        return cls.name

    def __repr__(self):
        return "{}: f(x) = {}".format(self.get_name(), self.formula)
