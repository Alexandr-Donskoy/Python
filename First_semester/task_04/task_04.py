import re


def clean_requirements(lines):
    result = {}
    for line in lines:
        if not isinstance(line, str):
            raise TypeError
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        # точный вид: имя==версия
        m = re.fullmatch(r"([A-Za-z0-9_-]+)==(\d+(?:\.\d+)*)", line)
        if not m:
            continue
        name = m.group(1).lower()
        version = m.group(2)
        # последняя корректная версия
        result[name] = version
    return [f"{name}=={result[name]}" for name in sorted(result)]