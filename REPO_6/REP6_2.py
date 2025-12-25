matrix_1 = [[2, 4, 3, 6], [5, 7, 1, 5]]
matrix_2 = [[2, 9, 0, 2], [3, 4, 7, 6]]
answer_matrix=[]
temp = []
# - - - - - - - - - - - - - - - - - - - - - - Простое решение
# for i1 in range(len(matrix_1)):
#     for i2 in range(len(matrix_2[0])):
#         temp.append(matrix_1[i1][i2] * matrix_2[i1][i2])
# for i in range(len(temp)):
#     if i < 4:
#         answer_matrix[0].append(temp[i])
#     else:
#         answer_matrix[1].append(temp[i])
# - - - - - - - - - - - - - - - - - - - - - - Замороченное решение (ниже)

for i, (item1, item2) in enumerate(zip(matrix_1, matrix_2)):
    # print(f"{i}   {item1} {item2}")
    answer_matrix.append([a*b for a,b in zip(item1, item2)])
print(answer_matrix)
print(answer_matrix[0], "Сумма строки:", sum(answer_matrix[0]))
print(answer_matrix[0], "Сумма строки:", sum(answer_matrix[1]))