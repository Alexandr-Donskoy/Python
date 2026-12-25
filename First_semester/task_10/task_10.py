def read_number(text):
    try:
        # bool не принимаем, хотя int(True) == 1
        if isinstance(text, bool):
            raise TypeError
        value = int(text)
    except (TypeError, ValueError):
        print("ошибка")
        return None
    else:
        print("успех")
        return value
    finally:
        print("готово")