def function1(x: int) -> int:
    def is_prime(x, d):
        if d * d > x:
            return 1
        if x % d == 0:
            return 0
        return is_prime(x, d + 1)

    if x < 2:
        return 0
    return is_prime(x, 2)