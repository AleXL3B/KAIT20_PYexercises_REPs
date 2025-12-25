number = int(input())
multiply = int(input())
matrix = [[0, 1], [2, 3]]


def numbers(n, y):
    print(list(map(lambda row: list(map(lambda x: n + x * y, row)), matrix)))


numbers(number, multiply)
