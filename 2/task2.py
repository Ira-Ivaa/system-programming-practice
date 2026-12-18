# Задание 2
# ======================================================================
# На вход функции поступает отсортированный список целых чисел в неубывающем порядке.
# Функция заменяет все повторяющиеся значения на тип данных None.
# Функция возвращает количество уникальных значений в списке и модернизированный список чисел.
#
# >> removeDuplicates([1, 1, 2])
# >> 2
# >> [1,2, None]
#
# >> removeDuplicates([0, 0, 1, 1, 2, 2, 3])
# >> 4
# >> [0, 1, 2, 3, None, None, None]

def remove_duplicates(list_num):
    count = 1
    if not list_num:
        return (0, [])
    for i in range(1, len(list_num)):
        if list_num[i] != list_num[count - 1]:
            list_num[count] = list_num[i]
            count += 1

    for i in range(count, len(list_num)):
        list_num[i] = None

    return count, list_num


print(remove_duplicates([1, 1, 2])) # (2, [1, 2, None])
print(remove_duplicates([0, 0, 1, 1, 2, 2, 3])) # (4, [0, 1, 2, 3, None, None, None])
print(remove_duplicates([])) # (0, [])
