import numpy as np
from scipy.optimize import linprog

c = np.array([-29, -45, 0, 0], dtype=float)

A_ub = np.array([[1, -1, -3, 0]], dtype=float)
b_ub = np.array([5], dtype=float)

A_eq = np.array([
    [2, 8, 1, 0],
    [4, 4, 0, 1]
], dtype=float)
b_eq = np.array([60, 60], dtype=float)

bounds = [
    (0, None),
    (0, 5),
    (0, 0.5),
    (-3, None)
]

res = linprog(
    c,
    A_ub=A_ub, b_ub=b_ub,
    A_eq=A_eq, b_eq=b_eq,
    bounds=bounds,
    method='highs'
)

print("Оптимальный план x:", res.x)
print("Минимальное значение целевой функции:", res.fun)