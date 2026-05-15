def fib(k: int) -> int:
    if k <= 1:
        return k
    return fib(k - 1) + fib(k - 2)