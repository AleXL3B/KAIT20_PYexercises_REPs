WholeThing= [['folder', 'coursework.doc', 'folder', 'pict.png','data.accdb'], ['icon.ico', 'script.js', 'index.html', 'style.css', 'prog.py'],['my_song.mp3', 'anapa-2003.jpg', 'cs_1.6.exe', 'folder', 'cheat.txt'],['notes.txt', 'main.py', 'work.pdf', 'cartoon.mp4', 'array.py'], ['project.psd', 'cycle.py', 'folder', 'cycle.js', 'turtle.py']]
print("\nНачальный список:")

for i in WholeThing: # вывод первого ТЗ
    print(i)

print("\nБез папок и с заменой data:")
for i,line in enumerate(WholeThing): # замена
    for i1,el in enumerate(line):
        if el=="folder":
            del WholeThing[i][i1]
        elif el=="data.accdb":
            WholeThing[i][i1] = "data.sql"

for i in WholeThing: # вывод второго ТЗ
    print(i)

Text=""
for i,line in enumerate(WholeThing):
    for i1,el in enumerate(line):
        if el[-3:]==".py":
            Text+=el+" "
print(f"\nВсе файлы PY: {Text}")
Text=""
for i,line in enumerate(WholeThing):
    for i1,el in enumerate(line):
        if el[-3:]==".js":
            el="New_"+el
            Text+=el+" "
print(f"Все New_файлы.js: {Text}")
            