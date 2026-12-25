def bin_to_dec(bin_str):
    if not isinstance(bin_str, str):
        raise TypeError
    if not bin_str:
        raise ValueError
    value = 0
    for ch in bin_str:
        if ch == "0":
            bit = 0
        elif ch == "1":
            bit = 1
        else:
            raise ValueError
        value = value * 2 + bit
    return value