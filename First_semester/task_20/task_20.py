def insertion_sort(nums):
    res = list(nums)  # копия, чтобы не менять исходный список
    for i in range(1, len(res)):
        key = res[i]
        j = i - 1
        # сдвигаем элементы больше key вправо
        while j >= 0 and res[j] > key:
            res[j + 1] = res[j]
            j -= 1
        res[j + 1] = key
    return res