mass = [14, -6, 3, 11, 6, 8.5, 99, -20, -6, 10, 40, 0.25, -4, 5]
mas = []
for i in mass:
    if i >= 0:
        mas.append(i)
print(sorted(mas))
print(sorted(mas,reverse=True))