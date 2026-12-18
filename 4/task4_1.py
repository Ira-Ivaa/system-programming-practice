# Задание 4.1
# ======================================================================
# На вход функции поступает список целых чисел, представляющих
# собой двоичное дерево.
# Функция возвращает True, в том случае, если ветви этого дерева симметричны,
# в ином случае возвращает False.
# >>f([1, 2, 2, 3, 4, 4, 3])
# >> True
# >> f([1, 2, 2, None, 3, None, 3])
# >> False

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


def is_symmetric_tree(tree):
    levels = get_levels(tree)

    for level in levels:
        size = len(level)
        for k in range(size // 2):
            if level[k] != level[size - 1 - k]:
                return False

    return True


print(is_symmetric_tree([1, 2, 2, 3, 4, 4, 3])) # True
print(is_symmetric_tree([1, 2, 2, None, 3, None, 3])) # False
