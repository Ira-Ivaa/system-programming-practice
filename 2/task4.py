# Задание 4
# ======================================================================
# Сумма трёх элементов списка
# На вход программы поступает список из целых чисел,
# программа выводит в консоль список неповторяющихся элементов, 
# которые в сумме дают искомое значение.
# targetValue = 0
# listNums = [-1, 0, 1, 2, -1, -4]
# >> [-1, -1, 2] (т.к. -1 + -1 + 2 = 0)
# >> [-1, 0, 1]  (т.к. -1 + 0 + 1 = 0)
#
# listNums = [0, 1, 1]
# >> [] (т.к. нет такой тройки элементов в сумме равной 0)
#
# listNums = [0, 0, 0]
# >> [0, 0, 0] (т.к. 0 + 0 + 0 = 0)

def three_sum(list_nums, target_value):
    nums = sorted(list_nums)
    result = []
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            for k in range(j + 1, len(nums)):
                if nums[i] + nums[j] + nums[k] == target_value:
                    triple =[nums[i], nums[j], nums[k]]
                    if triple not in result:
                        result.append(triple)

    return result

print(three_sum([-1, 0, 1, 2, -1, -4], 0)) # [[-1, -1, 2], [-1, 0, 1]]
print(three_sum([0, 1, 1], 0)) # []
print(three_sum([0, 0, 0], 0)) # [0, 0, 0]

