# Завдання 656: сума вкладу через m років (прості відсотки)

def deposit_total(n, p, m):
    # Щороку додається p відсотків від початкової суми n
    return n + n * p / 100 * m


# Введення суми, відсоткової ставки та кількості років та виклик функції
n = float(input())
p = float(input())
m = float(input())
print(f"{deposit_total(n, p, m):.2f}")