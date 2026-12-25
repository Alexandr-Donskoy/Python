import math


def complex_roots(z, n):
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError
    if n <= 0:
        raise ValueError

    x, y = z.real, z.imag
    r = math.hypot(x, y)          # модуль числа
    if r == 0:
        return [0j] * n

    phi = math.atan2(y, x)        # аргумент
    root_r = r ** (1 / n)         # модуль корня
    # аргумент k-го корня: (phi + 2*pi*k) / n
    return [
        complex(
            root_r * math.cos((phi + 2 * math.pi * k) / n),
            root_r * math.sin((phi + 2 * math.pi * k) / n),
        )
        for k in range(n)
    ]