# Задание 1
# ======================================================================
# На вход функции поступает отсортированный список целых чисел (по возрастанию) и искомое число.
# Функция возвращает индекс элемента
# списка, который равен этому числу.
# Если такого числа нет в списке,
# то функция возвращает предполагаемый индекс для этого числа.
#
# listNum = [1, 3, 5, 6]
# targetValue = 5
# >> 2
#
# listNum = [1, 3, 5, 6]
# targetValue = 2
# >> 1
#
# listNum = [1, 3, 5, 6]
# targetValue = 7
# >> 4
# 1 <= len(listNum) <= 10^4
# -10^4 <= listNum[i] <= 10^4
# -10^4 <= targetValue <= 10^4

def search_insert(list_num, target_value):
    for i in range(len(list_num)):
        if list_num[i] >= target_value:
            return i
    return len(list_num)

print(search_insert([1, 3, 5, 6], 5)) # 2
print(search_insert([1, 3, 5, 6], 2)) # 1
print(search_insert([1, 3, 5, 6], 7)) # 4
