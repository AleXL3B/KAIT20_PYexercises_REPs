lt = []
a =int(input())
for i in range(a):
    lt.append(int(input()))
print(*list(filter(lambda x: ((x % 5 == 0) and (x % 3 == 0)), lt)))