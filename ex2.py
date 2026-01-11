import numpy as np
from scipy.optimize import linprog
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch


'''
ОПТИМИЗАЦИЯ
'''

# Целевая функция: минимизировать транспортные расходы
# Переменные: [x_11, x_12, x_13, x_21, x_22, x_23]
c = [8, 6, 10, 9, 7, 5]
# Ограничения-равенства A_eq @ x = b_eq
A_eq = [
    [1, 1, 1, 0, 0, 0],
    [0, 0, 0, 1, 1, 1],
    [1, 0, 0, 1, 0, 0],
    [0, 1, 0, 0, 1, 0],
    [0, 0, 1, 0, 0, 1]
]
b_eq = [150, 250, 120, 180, 100]
# Границы переменных (все >= 0)
bounds = [
    (0, None),
    (0, None),
    (0, None),
    (0, None),
    (0, None),
    (0, None)
]
# Решение задачи
result = linprog(c, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')
# Вывод результатов
print("=== Транспортная задача снабжения военных баз ===")
print(f"Статус: {result.message}")

it = 0
for i in ['Склад 1', 'Склад 2']:
    for j in ['База Альфа', 'База Бета', 'База Гамма']:
        print(f'{i} -> {j}: {result.x[it]}')
        it += 1

print(f'Минимальная стоимость перевозки: {result.fun}')


'''
ВИЗУАЛИЗАЦИЯ
'''


fig, ax = plt.subplots(figsize=(14, 10))
# Координаты узлов
warehouses = {'Склад 1': (2, 8), 'Склад 2': (2, 3)}
bases = {'Альфа': (10, 10), 'Бета': (10, 5.5), 'Гамма': (10, 1)}
# Рисуем склады (прямоугольники)
for name, (x, y) in warehouses.items():
    box = FancyBboxPatch((x-1, y-0.5), 2, 1,
                         boxstyle="round,pad=0.1",
                         facecolor='lightblue',
                         edgecolor='darkblue',
                         linewidth=2,
                         alpha=0.8)
    ax.add_patch(box)
    ax.text(x, y, name, ha='center', va='center', fontsize=12,
            fontweight='bold')
    ax.text(x-1, y-1, f"Запас: {150 if name == 'Склад 1' else 250} т",
            fontsize=10, color='darkblue')

# Рисуем базы (прямоугольники)
for name, (x, y) in bases.items():
    box = FancyBboxPatch((x-1, y-0.5), 2, 1,
                         boxstyle="round,pad=0.1",
                         facecolor='lightcoral',
                         edgecolor='darkred',
                         linewidth=2,
                         alpha=0.8)
    ax.add_patch(box)
    ax.text(x, y, f"База\n{name}", ha='center', va='center',
            fontsize=12, fontweight='bold')
    # Потребности
    needs = {'Альфа': 120, 'Бета': 180, 'Гамма': 100}
    ax.text(x-1, y-1, f"Потребность: {needs[name]} т",
            fontsize=10, color='darkred')
# Оптимальные потоки
flows = [
    ('Склад 1', 'Альфа', 0, 8),
    ('Склад 1', 'Бета',  150,   6),
    ('Склад 1', 'Гамма', 0,  10),
    ('Склад 2', 'Альфа', 120,   9),
    ('Склад 2', 'Бета',  30, 7),
    ('Склад 2', 'Гамма', 100,  5)
]
# Рисуем потоки (стрелки)

for flow in flows:
    src, dst, volume, cost = flow
    if volume > 0:
        start = warehouses[src]
        end = bases[dst]

        # Толщина стрелки пропорциональна объёму
        linewidth = 0.5 + volume / 50

        norm_cost = (cost - 5) / (10 - 5)
        color = plt.cm.RdYlGn_r(norm_cost)

        arrow = FancyArrowPatch(start, end,
                                arrowstyle='->',
                                color=color,
                                linewidth=linewidth,
                                mutation_scale=30,
                                alpha=0.7)
        ax.add_patch(arrow)

        label_pos = 0.4

        dx = end[0] - start[0]
        dy = end[1] - start[1]
        label_x = start[0] + dx * label_pos
        label_y = start[1] + dy * label_pos

        # Поворачиваем текст по направлению стрелки
        angle = np.degrees(np.arctan2(dy, dx))

        ax.text(label_x, label_y,
                f"{volume} т, {cost} у.е",
                fontsize=9,
                bbox=dict(boxstyle="round,pad=0.2",
                          facecolor='white',
                          alpha=0.9,
                          edgecolor=color,
                          linewidth=1),
                ha='center',
                va='center',
                rotation=angle,  # текст вдоль стрелки
                rotation_mode='anchor')


ax.set_xlim(0, 12)
ax.set_ylim(0, 12)
ax.set_aspect('equal')
ax.axis('off')
ax.set_title('Оптимальный план снабжения военных баз',
             fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()
