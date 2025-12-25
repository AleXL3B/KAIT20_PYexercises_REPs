r = int(input())
g = int(input())
b = int(input())
if r == g == b == 0:
    print("черни")
elif r == g == b == 255:
    print("бели")
elif (r == 255) and (g == b == 0):
    print("красный")
elif (g == 255) and (r == b == 0):
    print("зеленый")
elif (b == 255) and (g == r == 0):
    print("синий")
else:
    print("нет цвета")