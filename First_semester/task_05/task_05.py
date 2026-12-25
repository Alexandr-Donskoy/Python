def check_password(password):
    if not isinstance(password, str):
        raise TypeError
    res = []
    if len(password) < 8:
        res.append("too_short")
    if not any(c.isdigit() for c in password):
        res.append("no_digit")
    if not any(c.isupper() for c in password):
        res.append("no_upper")
    if not any(c.islower() for c in password):
        res.append("no_lower")
    return res