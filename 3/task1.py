# Задание 1
# ======================================================================
# На вход программы подается количество строк, столбцов двухмерного списка.
# На вход программы подается строка с числовыми значениями.
# Программа выводит в консоль двухмерный список заданного размера.
# >> 3
# >> 3
# >> 1 2 3 4 5 6 7 8 9
# >> 1 2 3
#    4 5 6
#    7 8 9
#
# >> 2
# >> 4
# >> 1 1 1 1 0 0 0 0
# >> 1 1 1 1
#    0 0 0 0

def print_matrix(rows, cols, line):
    values = []
    for x in line.split():
        values.append(int(x))

    matrix = []
    index = 0
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(values[index])
            index += 1
        matrix.append(row)

    for row in matrix:
        print(*row)
    return matrix

print_matrix(3, 3, "1 2 3 4 5 6 7 8 9") # 1 2 3
#                                         4 5 6
#                                         7 8 9
print()
print_matrix(2, 4, "1 1 1 1 0 0 0 0") # 1 1 1 1
#                                       0 0 0 0

