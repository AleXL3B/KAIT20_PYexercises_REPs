def exam(input: str, letter: str):
    Count = 0
    for i in input:
        if letter == i.lower():
            Count += 1
    print(Count)


exam("My name is Sara.", "s")
