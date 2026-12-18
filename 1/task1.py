# Задание 1
# ======================================================================
# Пользователь вводит строку из английских символов(нижний и верхний регистр).
# Данная строка передаётся как аргумент функции reverseWovels(line),
# Функция возвращает строку с гласными буквами в обратном порядке.
# Результат работы функции выводится в консоль.
# >>hEllo WOrld
# >>hOllo WErld
# 	>>IceCreAm
# 	>>AceCreIm
#
def reverse_wovels(line):
    vowels = "aeiouAEIOU"

    found = []
    for ch in line:
        if ch in vowels:
            found.append(ch)

    result = ""
    for ch in line:
        if ch in vowels:

            result += found.pop()
        else:
            result += ch
            
    return result


line = input()
print(reverse_wovels(line))
