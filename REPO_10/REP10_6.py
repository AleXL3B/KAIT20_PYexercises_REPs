a = int(input())
b = int(input())
def cl(a,b):
    c = []
    if type(b) != None:
        for i in range(a):
            c.append(b)
    return c
print(cl(a,b))
