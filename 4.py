def sum_progress(a1,r,n):
    if n == 1:
        return a1
    an = a1 + (n - 1) * r
    return an + sum_progress(a1,r,n-1)