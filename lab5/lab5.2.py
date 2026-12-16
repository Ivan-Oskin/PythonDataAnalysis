import pandas as pd
import pyarrow as pa

s_64 = pd.Series([1, 2, None, 4, None], dtype="int64[pyarrow]")

s_arrow_dtype = pd.Series(["a", "b", None, "d"], dtype=pd.ArrowDtype(pa.string()))
s_string_alias = pd.Series(["a", "b", None, "d"], dtype="string[pyarrow]")

print("pd.ArrowDtype(pa.string()) -> dtype:", s_arrow_dtype.dtype)
print('"string[pyarrow]"          -> dtype:', s_string_alias.dtype)

df_original = pd.DataFrame({
    'id': [1, 2, 3, None, 5],
    'name': ['Alice', 'Bob', None, 'Dave', 'Eve'],
    'score': [10.5, None, 30.0, 40.5, 50.0],
    'flag': [True, False, None, True, False]
})

df_original.to_parquet("files/df.parquet", index=False)
df_read = pd.read_parquet("files/df.parquet", dtype_backend="pyarrow")



