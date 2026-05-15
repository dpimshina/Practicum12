def combin(n: int, k: int) -> int:
    if k == 0 or k == n:
        return 1
    if k > n or k < 0:
        return 0
    return combin(n - 1, k - 1) + combin(n - 1, k)