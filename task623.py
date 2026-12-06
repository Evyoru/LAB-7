# Завдання 623: найменше і найбільше число зі списку

def find_min_max(numbers):
    # Знаходимо найменше та найбільше число
    return min(numbers), max(numbers)


# Введення чисел в одному рядку та виклик функції
numbers = list(map(int, input().split()))
print(find_min_max(numbers))