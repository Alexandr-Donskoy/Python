def withdraw(balance, amount):
    # bool это подкласс int поэтому проверяем отдельно
    for x in (balance, amount):
        if isinstance(x, bool) or not isinstance(x, (int, float)):
            raise TypeError

    if amount <= 0:
        raise ValueError("Сумма должна быть положительной")
    if amount > balance:
        raise ValueError("Недостаточно средств")
    return balance - amount