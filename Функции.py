# def mediana(a, b, c):
#     if a < b and b < c or a > b and b > c:
#         return b
#     if b < a and a < c or b > a and a > c:
#         return a
#     if c < a and b < c or c > a and b > c:
#         return c
#
#
# num_1 = float(input('Число 1: '))
# num_2 = float(input('Число 2: '))
# num_3 = float(input('Число 3: '))
# print(mediana(num_1, num_2, num_3))
#
# print(__name__)


# Мой неправильный
# def ordinalDate(day, month, year):
#     return (f'{day}.{month}.{year}')
#
#
# def main():
#     day = int(input('Введите день: '))
#     month = int(input('Введите месяц: '))
#     year = int(input('Введите год: '))
#     date = ordinalDate(day, month, year)
#     print(date)
#
#
# if __name__ == "__main__":
#     main()

# Правильно

# def is_leap_year(year):
#     """Определяет, является ли год високосным."""
#     return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
#
# def ordinalDate(day, month, year):
#     """Вычисляет порядковый номер дня в году."""
#
#     days_in_month = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
#
#     if is_leap_year(year):
#         days_in_month[2] = 29  # Февраль в високосном году
#
#     ordinal_day = day
#     for i in range(1, month):
#         ordinal_day += days_in_month[i]
#
#     return ordinal_day
#
#
# def main():
#     day = int(input('Введите день: '))
#     month = int(input('Введите месяц: '))
#     year = int(input('Введите год: '))
#     ordinal_day = ordinalDate(day, month, year)
#     print(f'Порядковый номер дня: {ordinal_day}')
#
#
# if __name__ == "__main__":
#     main()
# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
def is_leap_year(year):
    return (year % 4 == 0 and year % 100 !=0)





def main():
    day = int(input('Введите первый день: '))
    month = int(input('Введите месяц: '))
    year = int(input('Введите год: '))
    ordinal_day = ordinalDate(day, month, year)
    print(f'Порядковый номер года: {ordinal_day}')