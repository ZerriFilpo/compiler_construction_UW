def count(n, acc):
    if n == 0:
        return acc
    i = 0
    s = 0
    while i < 3:
        if i == 1:
            s = s + 2
        else:
            s = s + 1
        i = i + 1
    x = acc
    y = x + s
    return count(n - 1, y)
print(count(1000000, 0))
