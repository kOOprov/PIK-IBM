from tabulate import tabulate

from lab_python_oop.exp import Exp
from lab_python_oop.sinh import Sinh
from lab_python_oop.cosh import Cosh


def main():
    x = 1  # точка, в которой считаем значения

    exp = Exp()
    sinh = Sinh()
    cosh = Cosh()

    table = [
        [str(exp), exp.value(x), str(exp.derivative()), exp.derivative().value(x)],
        [str(sinh), sinh.value(x), str(sinh.derivative()), sinh.derivative().value(x)],
        [str(cosh), cosh.value(x), str(cosh.derivative()), cosh.derivative().value(x)],
    ]

    headers = ["Функция", f"Значение в x={x}", "Производная", "Значение производной"]
    print(tabulate(table, headers=headers, tablefmt="simple"))

exp = Exp()
sinh = Sinh()
cosh = Cosh()
table = [
        [str(exp), exp.value(3), str(exp.derivative()), exp.derivative().value(3)],
        [str(sinh), sinh.value(3), str(sinh.derivative()), sinh.derivative().value(3)],
        [str(cosh), cosh.value(3), str(cosh.derivative()), cosh.derivative().value(3)],
    ]
if __name__ == "__main__":
    main()


def field(items, *args):
    assert len(args) > 0

    if len(args) == 1:
        key = args[0]
        for item in items:
            val = item.get(key)
            if val is not None:
                yield val
    else:
        for item in items:
            res = {key: item[key] for key in args if item.get(key) is not None}
            if res:
                yield res

print(field(table,"class"))