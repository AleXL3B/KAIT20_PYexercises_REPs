A=[[-446,281,-80],[465,432,-122],[13, "error", 8]]
summ=0
for i,list in enumerate(A):
    for j,el in enumerate(list):
        if el=="error":
            el=5
        summ+=el
print(f"Sum: {summ}")