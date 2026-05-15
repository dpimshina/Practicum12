def odd_list(a: List[int], n: int) -> List[int]:
    if n == 0:
        return []
    rest = odd_list(a, n - 1)
    if a[n - 1] % 2 == 0:
        return rest + [a[n - 1]]
    return rest