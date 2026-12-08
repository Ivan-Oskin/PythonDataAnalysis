import pandas as pd
import timeit
import os
from sqlalchemy import create_engine, text
import tracemalloc

engine = create_engine('sqlite:///databases/3/lab.db')

#4.1
emp_id = 2
query = text("select * from employees where id = :emp_id").bindparams(emp_id=emp_id)
df_safe = pd.read_sql(query, engine)
print(df_safe, "\n")

#4.2
DB_PATH = 'databases/4/lab.db'
engine = create_engine(f'sqlite:///{DB_PATH}')

if not os.path.exists(DB_PATH):
    df_init = pd.DataFrame({
        'id': range(1, 10001),
        'salary': [50000 + i for i in range(1, 10001)]
    })
    df_init.to_sql('employees', engine, if_exists='replace', index=False)

salary_test = 51000

def filter_in_sql():
    query = text("select * from employees where salary = :salary").bindparams(salary=salary_test)
    return pd.read_sql(query, engine)

def filter_in_pandas():
    df = pd.read_sql('select * from employees', engine)
    return df[df['salary'] == salary_test]

#4.3

time_pandas = timeit.timeit(filter_in_pandas, number=5)
time_sql = timeit.timeit(filter_in_sql, number=5)

print("Время для sql: ", time_sql, "\nВремя для pandas: ", time_pandas)

tracemalloc.start()
filter_in_sql()
current_sql, peak_sql = tracemalloc.get_traced_memory()
tracemalloc.stop()

tracemalloc.start()
filter_in_pandas()
current_pd, peak_pd = tracemalloc.get_traced_memory()
tracemalloc.stop()

print("потребление памяти:")
print(f"SQL:    {peak_sql / 1024:.2f} КБ")
print(f"Pandas: {peak_pd / 1024:.2f} КБ")
