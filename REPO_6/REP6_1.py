matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
ABABA=[]
f = 0
print("matrix")
for list in matrix:
    print(list)
    for i in list:
        if i%2==1:
            ABABA.append(i)
        else:
            f +=1
print("Нечётные числа matrix")
print(*ABABA)
print(f"кол-во чётных: {f}")