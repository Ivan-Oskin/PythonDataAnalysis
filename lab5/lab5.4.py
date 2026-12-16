import pandas as pd
import numpy as np
import random
import string

np.random.seed(42)
random.seed(42)

N = 200_000

def rand_description():
    # 15% случаев — None
    if random.random() < 0.15:
        return None
    length = random.randint(20, 50)
    return ''.join(random.choices(string.ascii_letters, k=length))

df = pd.DataFrame({
    'id': np.arange(N, dtype=np.int64),
    'category': np.random.choice(['A', 'B', 'C', 'D'], size=N),
    'description': [rand_description() for _ in range(N)],
    'value': np.random.rand(N)
})

df.to_csv("files/lab_data.csv", index=False)

df_standard = pd.read_csv("files/lab_data.csv")
df_arrow = pd.read_csv("files/lab_data.csv", dtype_backend="pyarrow")

print("память при обычном способе: ", df_standard.memory_usage(deep=True).sum() / 1024**2, " мб")
print("типы столбцов: ", df_standard.dtypes, "\n")

print("память при backend: ", df_arrow.memory_usage(deep=True).sum() / 1024**2, " мб")
print("типы столбцов: ", df_arrow.dtypes)

