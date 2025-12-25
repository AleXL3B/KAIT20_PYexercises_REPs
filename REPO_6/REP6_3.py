fruits = [['Banana', 'apple'], ['apricot', 'Avocado'], ['lime', 'lemon'], ['Mango', 'grapes']]
for i in fruits:
    for i1 in i:
        if i1[0].isupper()==True:
            print(i1)