# Завдання 685: площі трикутника, круга і прямокутника

def triangle_exists(a, b, c):
    # Кожна сторона має бути меншою за суму двох інших
    return a + b > c and a + c > b and b + c > a


def triangle_area(a, b, c):
    # Формула Герона, p - півпериметр (корінь - це степінь 0.5)
    p = (a + b + c) / 2
    return (p * (p - a) * (p - b) * (p - c)) ** 0.5


def circle_area(radius):
    # Число пі беремо як 3.14
    return 3.14 * radius * radius


def rectangle_area(width, height):
    return width * height


def calculate_area(shape, numbers):
    # Обираємо фігуру за назвою і друкуємо площу
    if shape == "triangle":
        a, b, c = numbers
        # Площу рахуємо лише якщо трикутник існує
        if triangle_exists(a, b, c):
            print(f"{triangle_area(a, b, c):.2f}")
        else:
            print("triangle does not exist")
    elif shape == "circle":
        print(f"{circle_area(numbers[0]):.2f}")
    elif shape == "rectangle":
        print(f"{rectangle_area(numbers[0], numbers[1]):.2f}")


# Введення назви фігури та її розмірів з нового рядка, та виклик функції
shape = input()
numbers = list(map(float, input().split()))
calculate_area(shape, numbers)