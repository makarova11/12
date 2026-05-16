def combin(n, k):
    if k > n:
        return 0
    if k == 0:
        return 1
    if k == n:
        return 1
    return combin(n-1, k-1) + combin(n-1, k)