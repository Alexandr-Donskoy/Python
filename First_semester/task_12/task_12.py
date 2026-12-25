def analyze_clubs(first, second, roster):
    a = set(first)
    b = set(second)
    r = set(roster)
    return {
        "any": a | b,              # хотя бы один кружок
        "both": a & b,             # оба кружка
        "only_first": a - b,       # только первый
        "none": r - (a | b),       # ни одного
    }