x = int(input())
y = int(input())
field = [["[ ]", "[ ]", "[ ]"], ["[ ]", "[ ]", "[ ]"], ["[ ]", "[ ]", "[ ]"]]


def begin(a, b, c):
    for i in range(x):
        if i + 1 == x:
            for i1 in range(y):
                if i1 + 1 == y:
                    field[i][i1] = " *"
    for i in range(len(field)):
        print(*field[i])


begin(field, x, y)
