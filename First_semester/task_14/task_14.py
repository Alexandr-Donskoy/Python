def make_counter(start=0):
    if isinstance(start, bool) or not isinstance(start, int):
        raise TypeError

    value = start  # состояние живёт в замыкании

    def counter():
        nonlocal value  # меняем внешнюю переменную
        value += 1
        return value

    return counter