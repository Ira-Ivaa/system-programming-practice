# Задание 5.1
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

def get_node(tree, index):
    if index < len(tree):
        return tree[index]
    return None


def is_same_tree(tree1, tree2):
    length = max(len(tree1), len(tree2))

    for i in range(length):
        if get_node(tree1, i) != get_node(tree2, i):
            return False

    return True


print(is_same_tree([1, 2, 3], [1, 2, 3])) # True
print(is_same_tree([1, 2, None], [1, None, 2])) # False
print(is_same_tree([3, 2, 3], [3, 3, 2])) # False
