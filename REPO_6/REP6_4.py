random_elements = [['toy', 'bee', 'cheese', 'ear'], [False, 'word', '0110110', 10], ['happiness', '(」゜ロ゜)」', 'luck', None], ['car', '<- code>', 4.7, True]]
for i, element in enumerate(random_elements):
    for i1, element1 in enumerate(element):
        if i1==1:
            print(element1)