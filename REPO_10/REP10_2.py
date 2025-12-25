b = input()
def punct(text):
    a = 0
    for i in text:
        if i in '?.,! ':
            a +=1
    return a
print(punct(b))