# Задание 6
# ======================================================================
# Префикс наибольшей длины.
# На вход функции поступает список строк, с случайным набором осмысленных слов
# на английском языке в верхнем и нижнем регистре.
# Программа находит префик наибольшей длины для всех строк в списке.
# >> longestCommonPrefix(["flight", "fLat", "FLOW", "flexible"])
# >> "fl"
#
# >> longestCommonPrefix(["hexlet", "Pycharm", "programming", "python", "SOFTWARE"])
# >> ""

def longest_common_prefix(words):
    if not words:
        return ""
    lower_words = []
    for w in words:
        lower_words.append(w.lower())
        
    words = lower_words
    prefix = ""
    for i in range(len(words[0])):
        ch = words[0][i]
        for w in words:
            if i >= len(w) or w[i] != ch:
                return prefix
        prefix += ch
    return prefix
print(longest_common_prefix(["flight", "fLat", "FLOW", "flexible"])) # "fl"
print(longest_common_prefix(["hexlet", "Pycharm", "programming", "python", "SOFTWARE"])) # ""

