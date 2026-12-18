# Задание 3
# ======================================================================
# На вход функции поступает отсортированный список целых чисел в неубывающем порядке и искомое значение.
# Функция возвращает индекс первого и последнего вхождения числа в список.
# >> [5, 7, 7, 8, 8, 8, 8, 10]
# >> 8
# >> [3, 6]
#
# >> [5, 7, 7, 8, 8, 8, 8, 10]
# >> 3
# >> [-1, -1]
#
# 0 <= len(listNum) <= 10^5
# -10^9 <= listNum[i] <= 10^9
# -10^9 <= targetValue <= 10^9

def search_range(list_num, target_value):
    if target_value not in list_num:
        return [-1, -1]
    first = list_num.index(target_value)

    last = len(list_num) - 1 - (list_num[::-1].index(target_value))
    return [first, last]

print(search_range([5, 7, 7, 8, 8, 8, 8, 10], 8)) # [3, 6]
print(search_range([5, 7, 7, 8, 8, 8, 8, 10], 3)) # [-1, -1]

