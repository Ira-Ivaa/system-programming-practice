# Задание 5.1
# ======================================================================
# На вход программы поступает квадратная матрица и некоторое целевое значение.
# Программа выводит в консоль количество вхождений этого числа в матрицу,
# список индексов вхождений. (n, [i,k])
#
# >> [[5, 7], [3, 7]]
# >> 7
# >> 2, [[0, 1],[1, 1]]
# (
#          k
#        i 5 7
#          3 7
# )
# >> [[5, 7], [3, 7]]
# >> 10
# >> 0, []

def find_in_matrix(matrix, target_value):
    indexes = []
    for i in range(len(matrix)):
        for k in range(len(matrix[i])):
            if matrix[i][k] == target_value:
                indexes.append([i, k])
    print(f"{len(indexes)}, {indexes}")
    return len(indexes), indexes

find_in_matrix([[5, 7], [3, 7]], 7) #  2, [[0, 1],[1, 1]]
find_in_matrix([[5, 7], [3, 7]], 10) #  0, []

