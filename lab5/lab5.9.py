import pandas as pd
import numpy as np
import pyarrow as pa
import dask.dataframe as dd
import timeit
np.random.seed(42)

N = 5_000_000
parquet_dir = "files/large_arrow_parquet.parquet"

categories = pa.array(np.random.choice(["A", "B", "C", "D", "E"], size=N), type=pa.string())
values = pa.array(np.random.uniform(0, 1000, size=N).round(2), type=pa.float64())
ids = pa.array(np.arange(N), type=pa.int64())

table = pa.table({
    "id": ids,
    "category": categories,
    "value": values,
})

df = table.to_pandas()

df.to_parquet(parquet_dir, index=False)

ddf_arrow = dd.read_parquet(
    parquet_dir,
    dtype_backend="pyarrow",
    engine="pyarrow"
)
pd_numpy = pd.read_parquet(parquet_dir)
pd_arrow = pd.read_parquet(parquet_dir, dtype_backend="pyarrow")

def dask_operation():
    return (
        ddf_arrow[ddf_arrow["value"] > 500]
        .groupby("category")["value"]
        .mean()
        .compute()
    )

def numpy_operation():
    return pd_numpy[pd_numpy["value"] > 500].groupby("category")["value"].mean()

def pandas_operation():
    return pd_arrow[pd_arrow["value"] > 500].groupby("category")["value"].mean()

time1 = timeit.timeit(dask_operation, number=10)
time2 = timeit.timeit(numpy_operation, number=10)
time3 = timeit.timeit(pandas_operation, number=10)

print("dask: ", time1)
print("numpy: ", time2)
print("pandas: ", time3)