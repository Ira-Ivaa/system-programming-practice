# Задание 4
# ======================================================================
# На вход программы подаётся строка из символов английского алфавита(верхний, нижний регистр), 
# символа пробел, знаком препинания, 
# представляющих собой последовательность осмысленных слов.
# Длина строки принадлежит интервалу [1; 10^4].
# Программа возвращает длину последнего слова.
# >>”hello students”
# >>8
# >>”fly me   to the moon   ”
# >>4
# >>”I found answer in first book.”
# >>4

import string

def length_of_last_word(line):
    last_word = line.split()[-1]
    last_word = last_word.strip(string.punctuation)
    return len(last_word)

line = input()
print(length_of_last_word(line))

