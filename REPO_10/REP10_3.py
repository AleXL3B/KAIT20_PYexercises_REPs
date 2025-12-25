c = int(input())
d = int(input())


def ccube(x, y):
    a = ''
    for i in range(y):
        for j in range(x):
            a += '*'

            if j == x - 1:
                a += '\n'

    return a


print(*ccube(c, d))