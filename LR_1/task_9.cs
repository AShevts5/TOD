from random import randint

n, m = 3, 3
matrix = [[randint(1, 10) for j in range(m)] for i in range(n)]

print("Матрица:")
for row in matrix:
    print(row)

print(f"Вторая строка матрицы: {matrix[1]}")
print(f"2-й элемент 3-й строки: {matrix[2][1]}")
print(f"Первый столбец: {[matrix[i][0] for i in range(n)]}")
print(f"3-й элемент 1-й строки: {matrix[0][2]}")
print(f"Последний элемент 2-й строки: {matrix[1][-1]}")