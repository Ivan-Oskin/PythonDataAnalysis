import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import pyarrow.dataset as ds
import numpy as np

np.random.seed(42)

N = 300_000

start_date = pd.Timestamp("2023-01-01")
end_date = pd.Timestamp("2024-12-31")
random_days = np.random.randint(0, (end_date - start_date).days + 1, size=N)
order_dates = start_date + pd.to_timedelta(random_days, unit="D")

df = pd.DataFrame({
    "order_id": np.arange(N, dtype=np.int64),
    "region": np.random.choice(["North", "South", "West", "East"], size=N),
    "order_date": order_dates,
    "amount": np.random.uniform(1, 1000, size=N).round(2),
    "customer": [f"cust_{i}" for i in np.random.randint(1, 10_000, size=N)],
})

df["year"] = df["order_date"].dt.year

table = pa.Table.from_pandas(df, preserve_index=False)

pq.write_to_dataset(
    table,
    root_path="files/sales_parquet",
    partition_cols=["region", "year"],
)

df_read_pandas = pd.read_parquet(
    "files/sales_parquet",
    filters=[
        ("region", "==", "North"),
        ("amount", ">", 500),
    ],
    dtype_backend="pyarrow",
)

ds_dataset = ds.dataset(
    "files/sales_parquet",
    format="parquet",
    partitioning="hive"
)

full_filter = (ds.field("region") == "North") & (ds.field("amount") > 500)
filtered_table = ds_dataset.to_table(filter=full_filter)

fragments_before = list(ds_dataset.get_fragments())

fragments_after_region = list(
    ds_dataset.get_fragments(filter=ds.field("region") == "North")
)

print(f"Фрагментов до:    {len(fragments_before)}")
print(f"Фрагментов после: {len(fragments_after_region)}")

filtered_df = filtered_table.to_pandas(types_mapper=pd.ArrowDtype)

print("Способ 1 :", len(df_read_pandas), "строк")
print("Способ 2 :", filtered_table.num_rows, "строк")