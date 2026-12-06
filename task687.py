# Завдання 687: курчата і кролики на фермі

def solve_farm_puzzle(heads, legs):
    # Перебираємо можливу кількість кроликів
    for rabbits in range(heads + 1):
        chickens = heads - rabbits
        # У курчат 2 лапи, у кроликів 4
        if chickens * 2 + rabbits * 4 == legs:
            print(chickens, rabbits)
            return
    print("NO SOLUTIONS!")


# Введення кількості голів і лап в одному рядку та виклик функції
heads, legs = map(int, input().split())
solve_farm_puzzle(heads, legs)