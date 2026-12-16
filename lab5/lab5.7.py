import pandas as pd
import dask.dataframe as dd
import timeit


X = ['a', 'b', 'c']
big_data = pd.DataFrame(
    {
        "1": [x for x in range(5_000_000)],
        "2": [X[i%3] for i in range(5_000_000)],
    }
)

big_data.to_parquet("files/big_parquet.parquet", index=False)
ddf = dd.read_parquet('files/big_parquet.parquet', blocksize='128MB')

def dask_operation():
    return (ddf[ddf["1"] > 500]
        .groupby("2")["1"]
        .mean())

def pandas_operation():
    return big_data[big_data["1"] > 500].groupby("2")["1"].mean()

time1 = timeit.timeit(dask_operation, number=10)
time2 = timeit.timeit(pandas_operation, number=10)

print("время dask: ", time1)
print("время pandas: ", time2)