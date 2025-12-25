n = int(input())
susch = ""
if len(str(n)) == 1:
    if n == 1:
        susch = "программист"
    elif str(n) in "234":
        susch = "программиста"
    else:
        susch = "программистов"
else:
    if str(n)[-1] == '1' and str(n)[-2] != '1':
        susch = "программист"
    elif str(n)[-1] in '234' and str(n)[-2] != '1':
        susch = "программиста"
    else:
        susch = "программистов"
print(n, susch)