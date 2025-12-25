b = input()
def upper(text):
    a = ''
    for i in text:
        if i in ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]:
            a += i
    return a
print(upper(b))