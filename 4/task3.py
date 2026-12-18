# Задание 3
# ======================================================================
# На вход программы поступает текстовый файл, где каждая строка содержит
# код символов кодировки UTF-8 в десятичной системе счисления.
#
# Правила кодировки UTF-8:
#
# Для 1-байтового кода, первый(по счёту) бит это "0".
# Для n-байтового кода, n+1(по счёту) бит это "0", а последующие байты начинаются с "10".
#
# кол-во байт 	шаблон двоичного кода
# 	1		0xxxxxxx
# 	2		110xxxxx 10xxxxxx
# 	3		1110xxxx 10xxxxxx 10xxxxxx
# 	4		11110xxx 10xxxxxx 10xxxxxx 10xxxxxx
#
# 197 130 1
# >> True
# (11000101 10000010 00000001) - возможный код символа из кодировки UTF-8
# 235 140 4
# >> False
# (11101011 10001100 00000100) - невозможный код символа из кодировки UTF-8

def is_utf8(numbers):
    i = 0
    while i < len(numbers):
        bits = format(numbers[i], "08b")

        if bits.startswith("0"):
            extra_bytes = 0
        elif bits.startswith("110"):
            extra_bytes = 1
        elif bits.startswith("1110"):
            extra_bytes = 2
        elif bits.startswith("11110"):
            extra_bytes = 3
        else:
            return False

        for j in range(extra_bytes):
            i = i + 1
            if i >= len(numbers):
                return False
            bits = format(numbers[i], "08b")
            if not bits.startswith("10"):
                return False

        i = i + 1

    return True


print(is_utf8([197, 130, 1])) # True
print(is_utf8([235, 140, 4])) # False
print()

possible = 0
impossible = 0

with open("codeUTF-8.txt", "r") as file:
    for line in file:
        parts = line.split()
        if len(parts) == 0:
            continue

        numbers = []
        for part in parts:
            numbers.append(int(part))

        result = is_utf8(numbers)
        print(line.strip(), "->", result)

        if result:
            possible = possible + 1
        else:
            impossible = impossible + 1

print()
print(f"Возможных кодов: {possible}")
print(f"Невозможных кодов: {impossible}")
