# Задание 2
# ======================================================================
# На вход программы поступает текстовый файл с числовыми данными.
# (data.txt)
# Формат данных в файле:
# номер записи, число1, число2, числоN
# 1 2, 3, 4, 5, 6, 10
# 2 10, 10, 10
# 3 5, 5, 100, 20, 6, 6
# 4 3, 3, 5, 5, 4, 4
#
# Программа сообщает количество строк в файле,
# программа запрашивает номер строки, выводит медианное значение
# по числам в строке.
#
# >> Введите номер строки:
# >> 2
# >> медианное значение в этой строке: 10.0
#
# >> Введите номер строки:
# >> 3
# >> медианное значение в этой строке: 6.0

def get_median(numbers):
    sorted_numbers = sorted(numbers)
    count = len(sorted_numbers)
    middle = count // 2

    if count % 2 == 1:
        return float(sorted_numbers[middle])

    return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2


lines = []
with open("data.txt", "r") as file:
    for line in file:
        if line.strip() != "":
            lines.append(line)

print(f"Количество строк в файле: {len(lines)}")

number = int(input("Введите номер строки: "))

if number < 1 or number > len(lines):
    print("Строки с таким номером нет")
else:
    line = lines[number - 1]
    parts = line.replace(",", "").split()

    numbers = []
    for i in range(1, len(parts)):
        numbers.append(int(parts[i]))

    median = get_median(numbers)
    print(f"медианное значение в этой строке: {median}")
