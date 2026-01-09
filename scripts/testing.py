A = [[1, 2, 3], [4, 5, 6, 7, 8], [9, 10, 11, 12]]


def l(a):
    b = 1
    for e in a:
        b *= len(e)
    return b


def f(a):
    c = l(a)
    s = 0
    while s != c:
        b = str()
        k = s
        for i in range(len(a)):
            j = k%len(a[i])
            b += str(a[i][j]) + " "
            k //= len(a[i])
        s += 1


f(A)

