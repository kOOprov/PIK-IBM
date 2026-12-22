import math

from lab_python_oop.function import Function


class Exp(Function):
    name = "Экспонента"
    formula = "e^x"

    def value(self, x):
        return math.exp(x)

    def derivative(self):
        return Exp()

    @classmethod
    def get_name(cls):
        return cls.name

    def __repr__(self):
        return "{}: f(x) = {}".format(self.get_name(), self.formula)
