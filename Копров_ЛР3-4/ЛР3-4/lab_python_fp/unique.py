class Unique(object):
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get('ignore_case', False)
        self.seen = set()

    def __iter__(self):
        return self

    def _key(self, item):
        if isinstance(item, str) and self.ignore_case:
            return item.lower()
        return item

    def __next__(self):
        while True:
            item = next(self.items)
            key = self._key(item)
            if key not in self.seen:
                self.seen.add(key)
                return item  # значение возвращается без изменений


if __name__ == '__main__':
    try:
        from lab_python_fp.gen_random import gen_random
    except ImportError:
        from gen_random import gen_random

    print(list(Unique([1, 1, 1, 1, 1, 2, 2, 2, 2, 2])))
    print(list(Unique([1, -1, 2, -2, 3])))
    print(list(Unique(gen_random(10, 1, 3))))
    data = ['a', 'A', 'b', 'B', 'a', 'A', 'b', 'B']
    print(list(Unique(data)))
    print(list(Unique(data, ignore_case=True)))
