def classify(n):
    i = 0
    small = 0
    mid = 0
    big = 0
    while i < n:
        if i < 10:
            small = small + 1
        else:
            if i < 100:
                mid = mid + 1
            else:
                big = big + 1
        i = i + 1
    print(small)
    print(mid)
    return big
print(classify(1000))
