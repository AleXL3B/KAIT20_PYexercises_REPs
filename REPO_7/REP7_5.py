matrix = [[1, 2, 3],
 [4, 5, 6],
 [7, 8, 9]]
summ = 0
for i,row in enumerate(matrix):
    summ+=matrix[i][i]
print(f"Sum: {summ}")