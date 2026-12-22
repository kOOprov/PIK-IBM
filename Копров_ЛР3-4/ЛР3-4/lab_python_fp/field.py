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


if __name__ == '__main__':
    functions = [
        {'name': 'exp', 'derivative': 'exp'},
        {'name': 'sinh', 'derivative': 'cosh'},
        {'name': 'cosh', 'derivative': 'sinh'},
        {'name': None, 'derivative': '2x'},
        {'name': None, 'derivative': None},
    ]
    print(list(field(functions, 'name')))
    for row in field(functions, 'name', 'derivative'):
        print(row)
