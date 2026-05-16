def sum_progress(a1,r,n)
    if n == 1:
        return a1
    return r + sum_progress(a1,r,n-1)