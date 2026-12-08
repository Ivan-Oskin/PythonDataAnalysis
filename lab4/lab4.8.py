import pandas as pd
import numpy as np
import duckdb
from sqlalchemy import create_engine
import timeit

N = 200000
events = pd.DataFrame(
    {
        'id' : [x for x in range(N)],
        'rand_int' : np.random.randint(1, 1000, size=N),
    }
)

#8.1-8.3

def duckdb_get_df():
    parquet_file_name = "databases/8/data.parquet"
    conn = duckdb.connect(database=':memory:')
    events.to_parquet(parquet_file_name)

    query = f"""
    select 
        avg(rand_int),
        count(*)
        from read_parquet('{parquet_file_name}')
    """

    return conn.execute(query).df()

#8.4

def pandas_sqlite_get_df():

    engine = create_engine(f'sqlite:///databases/8/lab.db')
    conn = engine.connect()
    events.to_sql('test', conn, index=False, if_exists='replace')
    query = """
        select avg(rand_int), count(*) from test
    """
    return pd.read_sql_query(query, conn)

time_duck = timeit.timeit(duckdb_get_df, number=1)
time_ps = timeit.timeit(pandas_sqlite_get_df, number=1)

print("Время duckDB: ", time_duck)
print("Время pandas -> sql -> pandas: ", time_ps)

