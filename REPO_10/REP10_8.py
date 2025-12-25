x,y = int(input()), int(input())
def square(x,y):
    a = []
    print(" -  " * y)
    for i in range(x):
        for j in range(y+1):
            if j != y:
                a.append(f"|{j+1}|")
            else:
                print(*a)
                a = []
    print(" -  " * y)
square(x,y)
