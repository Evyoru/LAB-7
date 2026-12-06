# Завдання 654: перевірка, чи рік високосний

def is_leap_year(year):
    # Кратний 400 - високосний, кратний 100 - ні, кратний 4 - високосний
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False


# Введення року та виклик функції
year = int(input())
print(is_leap_year(year))