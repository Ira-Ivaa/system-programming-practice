# Задание 4.2
# ======================================================================
# На вход функции поступает список целых чисел, представляющих собой двоичное дерево.
# Функция возвращает True, в том случае, если ветви этого дерева симметричны,
# в ином случае возвращает False.
# Если результат False, то функция печатает дерево в консоль и выводит сообщение с индексом узла,
# в которым данные не совпадают.
# >>f([1, 2, 2, 3, 4, 4, 3])
# >> True
#
# >> f([1, 2, 2, None, 3, None, 3])
# >> False
#    1
#  2   2
# . 3 . 3
# Данные расходятся в узле 2 (несовпадающие значения: None, 3)
# Результат 2: False

def get_levels(tree):
    levels = []
    start = 0
    size = 1

    while start < len(tree):
        level = []
        for i in range(start, start + size):
            if i < len(tree):
                level.append(tree[i])
            else:
                level.append(None)
        levels.append(level)
        start = start + size
        size = size * 2

    return levels


def print_tree(tree):
    levels = get_levels(tree)
    height = len(levels)

    for d in range(height):
        offset = 2 ** (height - d - 1) - 1
        gap = 2 ** (height - d) - 1

        line = " " * offset
        for k in range(len(levels[d])):
            value = levels[d][k]
            if value is None:
                line = line + "."
            else:
                line = line + str(value)
            if k < len(levels[d]) - 1:
                line = line + " " * gap

        print(line)


def is_symmetric_tree(tree):
    levels = get_levels(tree)

    for d in range(len(levels)):
        level = levels[d]
        size = len(level)
        for k in range(size // 2):
            left = level[k]
            right = level[size - 1 - k]
            if left != right:
                left_index = 2 ** d - 1 + k
                right_index = 2 ** d - 1 + size - 1 - k
                print_tree(tree)
                print(f"Данные расходятся на уровне {d}, в узлах {left_index} и {right_index} "
                      f"(несовпадающие значения: {left}, {right})")
                return False

    return True


print(f"Результат 1: {is_symmetric_tree([1, 2, 2, 3, 4, 4, 3])}") # Результат 1: True
print()
print(f"Результат 2: {is_symmetric_tree([1, 2, 2, None, 3, None, 3])}") #    1
#                                                                          2   2
#                                                                         . 3 . 3
#                                                                         Данные расходятся на уровне 2, в узлах 3 и 6 (несовпадающие значения: None, 3)
#                                                                         Результат 2: False
