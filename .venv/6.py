def degree5(n: int) -> int:
    if n == 1:
        return 0
    if n % 5 != 0:
        return -1
    res = degree5(n // 5)
    if res == -1:
        return -1
    return res + 1