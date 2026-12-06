# Завдання 625: перетворення рядка у великі літери за умовою

def uppercase_if_enough_capitals(text, n, m):
    count = 0
    # Рахуємо великі літери лише в перших m символах
    for letter in text[:m]:
        if letter.isupper():
            count += 1
    # Якщо великих літер достатньо - робимо весь рядок великим
    if count >= n:
        return text.upper()
    return text


# Введення рядка, потім чисел n і m з нового рядка, та виклик функції
text = input()
n, m = map(int, input().split())
print(uppercase_if_enough_capitals(text, n, m))