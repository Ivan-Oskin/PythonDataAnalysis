import pandas as pd
from sqlalchemy import create_engine

#3.1

conn = create_engine('sqlite:///databases/3/lab.db')

#3.2

employees = pd.DataFrame(
    {
        'id' : [i for i in range(3)],
        'name' : ['Вася', 'Петя', 'Лёня'],
        'department' : ['IT', 'HR', 'Finance'],
        'salary' : [80000, 60000, 120000],
        'hire_date': ['2021-01-15', '2020-11-01', '2022-03-10']
    }
)

#3.3

employees.to_sql('employees', conn, if_exists='replace', index=False)


#3.4

print(pd.read_sql_table('employees', conn,), "\n")
print(pd.read_sql_query("select * from employees", conn))
