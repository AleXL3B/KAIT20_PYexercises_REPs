bin_sy = ['11011111', '11011101', '11000111', '11011100', '11011110']
Most=0
least=999
for i in bin_sy:
    numb=int(i,2)
    print(numb)
    if numb<least:
        least=numb
    if numb>Most:
        Most=numb
print(f"Min: {least}")
print(f"Max: {Most}")