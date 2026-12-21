import numpy as np
import pandas as pd

np.random.seed(42)
n_rows = 200
dates = pd.date_range(start="2023-10-01", periods=n_rows, freq="D")

df = pd.DataFrame(
    {
        "date": dates,
        "revenue": np.random.uniform(1000, 10000, n_rows).round(2),
        "users": np.random.randint(50, 500, n_rows),
        "conversion": np.random.uniform(0.01, 0.15, n_rows).round(4),
        "channel": np.random.choice(
            ["organic", "ads", "email", "social"], n_rows
        ),
        "region": np.random.choice(["North", "South", "East", "West"], n_rows),
    }
)

