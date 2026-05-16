def function1(x):
    def helper(divisor):
    if divisor == x:
        return 1
    if x % divisor == 0:
        return 0
    return helper(divisor + 1)

    if x == 1:
        return 0
    return helper(2)