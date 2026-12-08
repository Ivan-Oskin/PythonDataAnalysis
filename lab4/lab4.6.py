import pandas as pd
from sqlalchemy import create_engine
import numpy as np
import timeit
import sqlite3

N = 200000
events = pd.DataFrame(
    {
        'id' : [x for x in range(N)],
        'rand_int' : np.random.randint(1, 1000, size=N),
    }
)
DB_PATH = 'databases/6/lab.db'
engine = create_engine(f'sqlite:///{DB_PATH}')

#6.1-6.2

def save_default():
    events.to_sql('test', engine, if_exists='replace', index=False)

time_default = timeit.timeit(save_default, number=1)

def save_multi():
    events.to_sql('test_multi', engine, if_exists='replace', index=False, method='multi', chunksize=1000)

time_multi = timeit.timeit(save_multi, number=1)

def save_bulk():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("drop table if exists test")
    cursor.execute("""
                   create table test
                   (
                       id    integer,
                       rand_int integer
                   )
                   """)

    data_tuples = list(events.itertuples(index=False, name=None))
    cursor.executemany("insert into test values (?, ?)", data_tuples)
    conn.commit()
    conn.close()

time_bulk = timeit.timeit(save_bulk, number=1)

print("время по умолчанию: ", time_default)
print("время multi: ", time_multi)
print("время bulk: ", time_bulk)

#6.3

def save_append():
    events.to_sql('test', engine, if_exists='append', index=False)

def save_replace():
    events.to_sql('test', engine, if_exists='replace', index=False)

time_append = timeit.timeit(save_append, number=1)
time_replace = timeit.timeit(save_replace, number=1)

print("время append: ", time_append)
print("время replace: ", time_replace)
