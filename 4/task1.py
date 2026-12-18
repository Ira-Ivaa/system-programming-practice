# Задание 1
# ======================================================================
# На вход программы поступает текстовый файл с данными
# по температуре за год. (data_weather.txt)
# Формат данных в файле:
# номер записи, дата записи, температура
#
# 1 2026-01-01 -5
# 2 2026-01-02 -3
# 3 2026-01-03  0
# 4 2026-01-04  0
#
# Программа выводит в консоль количество дней, в которые температура росла по месяцам:
#
# Январь: 10
# Февраль: 4
# ...
# Декабрь: 3

months = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
          "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]

counts = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

previous_temperature = None

with open("data_weather.txt", "r") as file:
    for line in file:
        parts = line.split()
        date = parts[1]
        temperature = int(parts[2])
        month = int(date.split("-")[1])

        if previous_temperature is not None and temperature > previous_temperature:
            counts[month - 1] = counts[month - 1] + 1

        previous_temperature = temperature

for i in range(12):
    print(f"{months[i]}: {counts[i]}")
