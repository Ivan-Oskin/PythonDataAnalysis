import pandas as pd
import numpy as np
import pyarrow as pa
import random
import string
import pyarrow.compute as pc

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

table = pa.Table.from_pandas(df)

print(table.schema)
print(f"\nКоличество строк: {table.num_rows}")

mask = pc.and_(
    pc.greater(table['value'], 0),
    pc.not_equal(table['category'], "D")
)
filtered_table = table.filter(mask)

grouped = filtered_table.group_by('category').aggregate([
    ('value', 'mean')
])
print("\nсредние значения: \n", grouped)

filtered_df = filtered_table.to_pandas(types_mapper=pd.ArrowDtype)

print("типы: \n", filtered_df.dtypes)

