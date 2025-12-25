b = []
c = []
d = []
a = int(input())
for i in range(a):
    a = int(input())
    if a == 0:
        b.append(a)
    elif a > 0:
        c.append(a)
    else:
        d.append(a)
print(sum(d))
if len(c) > 0:
    print(sum(c)/len(c))
else:
    print("-")
for i in range(len(b)):
    b[i] = '*'
print(b)