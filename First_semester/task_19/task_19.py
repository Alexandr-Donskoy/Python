def binary_search(nums, target):
    if not isinstance(nums, list):
        raise TypeError

    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1   # ищем правее
        else:
            hi = mid - 1   # ищем левее
    return -1