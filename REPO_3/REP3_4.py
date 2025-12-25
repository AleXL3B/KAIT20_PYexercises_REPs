a = input("что за фигура?")
if a.lower() == "треугольник":
    print("введи сторону и высоту прилежащюю к ней")
    b = int(input())
    h = int(input())
    print(b*h/2)
elif a.lower() == "прямоугольник":
    print("введи 2 смежные стороны")
    c = int(input())
    d = int(input())
    print(c*d)
elif a.lower() == "круг":
    print("введи радиус")
    r = int(input())
    print(3.14*r**2)
else:
    print("нет такой фигуры")