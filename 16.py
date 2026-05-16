def ten_to_n(x, n):
    if x == 0:
        return ""
    numbers = "0123456789ABCDEF"
    number = numbers[x % n]
    return ten_to_n(x // n, n) + number