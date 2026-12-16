import pandas as pd
import modin.pandas as mpd
import timeit

X = ['a', 'b', 'c']
big_data = pd.DataFrame(
    {
        "1": [x for x in range(5_000_000)],
        "2": [X[i%3] for i in range(5_000_000)],
    }
)

df_modin = mpd.DataFrame(big_data)

def pandas_operation():
    return big_data[big_data["1"] > 500].groupby("2")["1"].mean()

def modin_operation():
    return df_modin[df_modin["1"] > 500].groupby("2")["1"].mean()

time1 = timeit.timeit(modin_operation, number=10)
time2 = timeit.timeit(pandas_operation, number=10)

print("время modin: ", time1)
print("время pandas: ", time2)
