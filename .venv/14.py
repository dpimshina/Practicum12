def numbers(x: int) -> None:
    if x < 10:
        print(x)
        return
    numbers(x // 10)
    print(x % 10)