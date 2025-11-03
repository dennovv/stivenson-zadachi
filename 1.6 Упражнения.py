# 9. Сложные проценты
#
# мое
# deposit = float(input('Первоначальный депозит: '))
# one_year_percent = deposit / 100 * 4 + deposit
# second_yaer_percent = one_year_percent / 100 * 4 + one_year_percent
# third_yaer_percent = second_yaer_percent / 100 * 4 + second_yaer_percent
# print(one_year_percent, second_yaer_percent, round(third_yaer_percent, 2))

# нейро


# deposit = float(input("Введите сумму первоначального депозита: "))
#
# interest_rate = 0.04
#
# for year in range(1, 4):
#     deposit = deposit * (1 + interest_rate)
#     print(f"Сумма на счету в конце {year}-го года: {round(deposit, 2)}")


# Упражнение 10. Арифметика

import math
#
# a = int(input('Введите целое число: '))
# b = int(input('Введите целое число: '))
#
# print('Сумма a и b: ', a + b)
# print(a - b)
# print(a * b)
# print(a // b)
# print(a % b)
# print(a ** b)
# print(math.log(a))

# нейро

# a = int(input("Введите первое целое число a: "))
# b = int(input("Введите второе целое число b: "))
#
# print(f"Сумма a + b = {a + b}")
# print(f"Разница a - b = {a - b}")
# print(f"Произведение a * b = {a * b}")
#
# if b != 0:
#     print(f"Частное a / b = {a / b}")
#     print(f"Остаток от деления a % b = {a % b}")
# else:
#     print("Деление на ноль невозможно!")
#
# if a > 0:
#     print(f"Десятичный логарифм числа a: {math.log10(a)}")
# else:
#     print("Логарифм отрицательного или нуля не определен!")
#
# print(f"a в степени b = {a ** b}")

# import random
#
# n = int(input('Введите кол-во чисел: '))
# numbers = [random.randint(-100, 100) for _ in range(n)]
# bufer_iter = iter(numbers)
#
# while True:
#     try:
#         print(next(bufer_iter))
#
#     except StopIteration:
#         print('Конец')
#         break
import random

class RandomNumbers:
    def __init__(self, limit):
        self.__limit = limit
        self.__counter = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.__counter < self.__limit:
            self.__counter += 1
            return random.randint(0, 10)
        else:
            raise StopIteration

my_iter = RandomNumbers(limit=3)

for num in my_iter:
    print(num)



