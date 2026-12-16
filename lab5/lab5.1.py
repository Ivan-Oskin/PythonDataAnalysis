import pandas as pd
import timeit
import random
import string

#1.1

N = 1000000
def rand_str(length=12):
    return ''.join(random.choices(string.ascii_letters, k=length))

df = pd.DataFrame({
    '1': [rand_str() for _ in range(N)],
    '2': [rand_str() for _ in range(N)],
    '3': [rand_str() for _ in range(N)],
})

#1.2

mem = df.memory_usage(deep=True).sum()
print(f"Память NumPy: {mem / 1024**2:.2f} МБ")

#1.3

df_arrow = df.convert_dtypes(dtype_backend="pyarrow")
mem_arrow = df_arrow.memory_usage(deep=True).sum()
print(f"Память Arrow: {mem_arrow / 1024**2:.2f} МБ")

#1.4

time1 = timeit.timeit(lambda: df.groupby('3').count(), number=1)
time2 = timeit.timeit(lambda: df_arrow.groupby('3').count(), number=1)

print("время для NumPy: ", time1)
print("Время для Arrow: ", time2)