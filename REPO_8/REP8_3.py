dic = {}
while len(dic) < 3:
    try:
        k = int(input("ключ введи"))
        v = input("введи значение")
        dic[k] = v
    except ValueError:
        print("Дай число ...")
print(dic)