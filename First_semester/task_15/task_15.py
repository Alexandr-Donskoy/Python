def flatten(items):
    if not isinstance(items, list):
        raise TypeError

    res = []
    for x in items:
        if isinstance(x, list):
            # вложенный список разворачиваем рекурсивно
            res.extend(flatten(x))
        else:
            res.append(x)
    return res