def degree5(n):
    if n == 1:
        return 0
    if n % 5 != 0:
        return -1
    return 1 + degree5(n // 5)