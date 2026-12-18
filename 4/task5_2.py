# Задание 5.2
# ======================================================================
# На вход функции поступает два списка целых чисел,
# каждый из которых представляет собой двоичное дерево.
# Функция возвращает True, в том случае, если деревья идентичны друг другу.
#
# >>f([1, 2, 3], [1, 2, 3])
# >> True
# >>f([1, 2, None], [1, None, 2])
# >> False
# >>f([3, 2, 3], [3, 3, 2])
# >> False
#
# Если результат False, то функция печатает узлы деревьев, в которым данные не совпадают.

def get_node(tree, index):
    if index < len(tree):
        return tree[index]
    return None


def is_same_tree(tree1, tree2):
    length = max(len(tree1), len(tree2))
    same = True

    for i in range(length):
        value1 = get_node(tree1, i)
        value2 = get_node(tree2, i)
        if value1 != value2:
            print(f"Данные не совпадают в узле {i}: {value1} и {value2}")
            same = False

    return same


print(is_same_tree([1, 2, 3], [1, 2, 3])) # True
print()
print(is_same_tree([1, 2, None], [1, None, 2])) # Данные не совпадают в узле 1: 2 и None
#                                                 Данные не совпадают в узле 2: None и 2
#                                                 False
print()
print(is_same_tree([3, 2, 3], [3, 3, 2])) # Данные не совпадают в узле 1: 2 и 3
#                                           Данные не совпадают в узле 2: 3 и 2
#                                           False
