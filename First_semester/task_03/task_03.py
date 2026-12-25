VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def _roman_to_int(chars):
    total = 0
    for i, ch in enumerate(chars):
        v = VALUES[ch]
        # если текущее меньше следующего — вычитаем
        if i + 1 < len(chars) and v < VALUES[chars[i + 1]]:
            total -= v
        else:
            total += v
    return total


def roman_list(text):
    if not isinstance(text, str):
        raise TypeError

    result = []
    current = []
    # идём по символам вручную, без split
    for ch in text + "!":
        if ch == "!":
            if current:
                result.append(_roman_to_int(current))
                current = []
        else:
            if ch not in VALUES:
                raise ValueError
            current.append(ch)
    return result