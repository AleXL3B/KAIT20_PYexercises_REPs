a = int(input())
b = int(input())
h = int(input())
if b > h > a:
    print("норма")
elif h > b:
    print("пересып")
else:
    print("недосып")