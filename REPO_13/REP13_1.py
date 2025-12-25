alph:str="абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
answer:str=input("Ввод: ")
print(alph)
temp:str=""
cursor:int=0
new_alph:str=""
for i,letter in enumerate(answer): # В каждой букве из Ввода
    if letter in alph: # Если буква есть в алфавите
        alph=alph.replace(f"{letter}","")
        temp=temp+f"{letter}"
alph=temp+alph
print(temp)
print(new_alph)
print(alph)