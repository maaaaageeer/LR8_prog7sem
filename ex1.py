import numpy as np
from scipy.optimize import linprog
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

'''
ОПТИМИЗАЦИЯ
'''

# Целевая функция (для максимизации прибыли нужно минимизировать -P)
c = [-8000, -12000]
# Ограничения-неравенства A_ub @ x <= b_ub
A_ub = [
    [2, 3],
    [4, 6],
    [1, 2]
]
b_ub = [250, 500, 150]
# Границы переменных
bounds = [
    (0, None),
    (0, None)
    ]
# Решение задачи
result = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method='highs')

x1_max = result.x[0]
x2_max = result.x[1]
max_profit = -result.fun

# Вывод результатов
print("=== Задача оптимизации производства электроники ===")
print(f"Статус: {result.message}")

print(f'Оптимальное количество смартфонов: {x1_max}, планшетов: {x2_max}')
print(f'Максимальная прибыль: {max_profit}')


'''
ВИЗУАЛИЗАЦИЯ
'''
fig, ax = plt.subplots(figsize=(10, 8))
# Диапазон значений
x1 = np.linspace(0, 150, 400)
# Границы ограничений (выразите x_2 через x_1)
x2_constr1 = (240 - 2 * x1) / 3
x2_constr2 = (480 - 4 * x1) / 6
x2_constr3 = (150 - x1) / 2
# Построение прямых ограничений
ax.plot(x1, x2_constr1, label='Ограничение по процессору')
ax.plot(x1, x2_constr2, label='Ограничение по ОЗУ')
ax.plot(x1, x2_constr3, label='Ограничение по аккумуляторам')
ax.axvline(0, label='Ограничение по количеству смартфонов', color='gray')
ax.axhline(0, label='Ограничение по количеству плантшетов', color='gray')

# Закрашивание допустимой области

vertices = [
    (0, 0),
    (120, 0),
    (30, 60),
    (0, 75),
]

ax.add_patch(Polygon(vertices, color='lightblue', alpha=0.6,
                     label='Допустимая область'))
# Оптимальная точка
ax.plot(x1_max, x2_max, 'o', label='Максимальная прибыль')

# Линии уровня целевой функции
ax.plot(x1, (max_profit-8000*x1)/12000, alpha=0.5,
        label=f'Максимальная прибыль = {max_profit}')

delta = 40000
for level in range(0, int(max_profit)+1, delta):
    x2_level = (level - 8000 * x1) / 12000
    style = 'k:'
    ax.plot(x1, x2_level, style, alpha=0.5)

ax.set_xlabel('x₁ (смартфоны)', fontsize=12)
ax.set_ylabel('x₂ (планшеты)', fontsize=12)
ax.set_title('Задача оптимизации производства: Геометрическое представление',
             fontsize=14)
ax.legend()
ax.grid(True, alpha=0.3)
plt.show()
