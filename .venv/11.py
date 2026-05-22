def ind_maxlist(a):
    if len(a) == 1:
        return 0

    index = ind_maxlist(a[1:]) + 1

    if a[0] >= a[index]:
        return 0

    return index
