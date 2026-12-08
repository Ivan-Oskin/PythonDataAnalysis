import timeit
import sqlite3
import os

DB_PATH = 'databases/7/lab.db'
# На всякий случай создаем папку (если ее нет)
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

if os.path.exists(DB_PATH):
    os.remove(DB_PATH)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

#7.1
cursor.execute('''
    create table if not exists test (
        id integer primary key,
        name text not null,
        weight real not null
)
''')

data = [(i, f"user_{i}", float(i/34)) for i in range(1000000)]

cursor.executemany('''
insert into test (id, name, weight) values (?, ?, ?)
''', data)
conn.commit()

#7.2-7.3

def find_name():
    cursor.execute('''
    select * from test where name = ?''', ("user_6767",))

time_without_index = timeit.timeit(find_name, number=1)

cursor.execute("CREATE INDEX idx_test_name ON test(name);")
conn.commit()

time_with_index = timeit.timeit(find_name, number=1)

print("время без индекса: ", time_without_index)
print("время с индексом: ", time_with_index)
