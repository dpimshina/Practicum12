def ten_to_n(x: int, n: int) -> str:
    digits = "0123456789ABCDEF"

    def helper(num: int) -> str:
        if num == 0:
            return ""
        return helper(num // n) + digits[num % n]

    if x == 0:
        return "0"
    return helper(x)