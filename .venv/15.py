def ten_to_bin(x: int) -> str:
    def helper(num: int) -> str:
        if num == 0:
            return ""
        return helper(num // 2) + str(num % 2)

    if x == 0:
        return "0"
    return helper(x)