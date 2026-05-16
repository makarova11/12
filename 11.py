def ind_maxlist(a):
    if len(a) == 1:
        return 0
    ind_rest = ind_maxlist(a[1:])
    if a[0] >= a[ind_rest + 1]:
        return 0
    else:
        return ind_rest + 1