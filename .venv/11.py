def ind_maxlist(a: List[int]) -> int:
    if not a:
        raise ValueError("Список пуст")

    def helper(lst: List[int], idx: int) -> int:
        if len(lst) == 1:
            return idx
        max_idx_rest = helper(lst[1:], idx + 1)
        return idx if lst[0] >= lst[max_idx_rest - idx] else max_idx_rest

    return helper(a, 0)