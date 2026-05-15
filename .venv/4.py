def sum_progress(a1: float, r: float, n: int) -> float:
    if n == 1:
        return a1
    return a1 + sum_progress(a1 + r, r, n - 1)