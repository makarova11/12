def numbers(x):
    if x == 0:
        return
    print(x % 10)
    numbers(x // 10)
