import pandas as pd
from sqlalchemy import create_engine
import numpy as np
import tracemalloc
import os
import timeit


#5.1
N = 2000000
events = pd.DataFrame(
    {
        'id' : [x for x in range(N)],
        'rand_int' : np.random.randint(1, 1000, size=N),
    }
)

DB_PATH = 'databases/5/lab.db'
engine = create_engine(f'sqlite:///{DB_PATH}')

if not os.path.exists(DB_PATH):
    events.to_sql('test', engine, if_exists='replace', index=False, chunksize=100_000)

#5.2

def read_full():
    return pd.read_sql('select * from test', engine)

tracemalloc.start()
time_full = timeit.timeit(read_full, number=1)
current, peak_full = tracemalloc.get_traced_memory()
tracemalloc.stop()

print(f"пиковая память при загрузке всей таблицы: {peak_full /(1024*1024):.2f} МБ")
print("время: ",time_full)

#5.3-5.4

def avg_memory():
    total_sum = 0
    count = 0
    for chunk in pd.read_sql('select * from test', engine, chunksize=100_000):
        total_sum += chunk['rand_int'].sum()
        count += len(chunk)
    return total_sum / count

def avg_sql():
    return pd.read_sql('select avg(rand_int) from test', engine)


tracemalloc.start()
time_memory = timeit.timeit(avg_memory, number=1)
current, peak_chunked = tracemalloc.get_traced_memory()
tracemalloc.stop()

print(f"\nпамять при агрегации по чанкам: {peak_chunked/(1024*1024):.2f} MB")
print("время: ", time_memory)

tracemalloc.start()
time_sql = timeit.timeit(avg_sql, number=1)
current, peak_sql = tracemalloc.get_traced_memory()
tracemalloc.stop()
print(f"\nПамять при SQL-агрегации: {peak_sql/(1024*1024):.2f} МБ")
print("время: ", time_sql)
