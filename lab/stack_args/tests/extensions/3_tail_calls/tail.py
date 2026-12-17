def tail_sum(n, acc):
    if n == 0:
        return acc
    return tail_sum(n - 1, acc + n)
print(tail_sum(10000000, 0))
