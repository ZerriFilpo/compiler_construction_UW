def mix(a, b, c):
    x = a
    y = b
    z = c
    t = x + y
    u = t
    v = u + z
    w = v
    return w
p = 7
q = p
r = q
s = mix(r, q, p)
k = s
print(k)
print(mix(k, r, q))
