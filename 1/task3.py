# Задание 3
# ======================================================================
# На вход программы подаётся целевое значение уникальных символов targetValue, 
# функция findTarget() возвращает количество вхождений искомого значения в строке.
# targetValue = “aA”
# line = “aAAbb”
# >> 3
# targetValue = “t”
# line = “TEXTWORDdoc”
# >> 0

def find_target(target_value, line):
    count = 0
    for ch in line:
        if ch in target_value:
            count += 1
    return count


target_value = input("targetValue = ")
line = input("line = ")
print(find_target(target_value, line))

