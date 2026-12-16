import pandas as pd
import pyarrow as pa
from datetime import datetime

#3.1

table = pa.table({
    'int': pa.array([1, 2, 3], type=pa.int64()),
    'str': pa.array(['a', 'b', 'd'], type=pa.string()),
    'ts': pa.array([
        datetime(2024, 1, 1),
        datetime(2024, 6, 15),
        datetime(2024, 12, 31)
    ], type=pa.timestamp('ms')),
    'bool': pa.array([True, False, True], type=pa.bool_())
})
print(table, "\n")

#3.2

df = table.to_pandas(types_mapper=pd.ArrowDtype)
print(df, "\n")

#3.3

df_default = table.to_pandas()
print(df_default, "\n")
