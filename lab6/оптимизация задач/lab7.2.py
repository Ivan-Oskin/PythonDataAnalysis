import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

weights = np.array([20, 30, 40, 25, 15, 35, 10, 45, 50, 20], dtype=float)
values  = np.array([40, 60, 70, 50, 30, 65, 20, 80, 90, 35], dtype=float)

n = len(weights)

c = -values

constraints = LinearConstraint(weights, -np.inf, 100.0)

bounds = Bounds(np.zeros(n), np.ones(n))
integrality = np.ones(n, dtype=int)

res = milp(
    c=c,
    integrality=integrality,
    bounds=bounds,
    constraints=constraints,
)

print("Выбранные предметы (x):", res.x)
print("Суммарный вес:", weights @ res.x)
print("Максимальная ценность:", -res.fun)