import pandas as pd
import numpy as np
from sqlalchemy import create_engine

conn = create_engine('sqlite:///databases/3/lab.db')

query = """
select salary, hire_date from employees where salary > 70000
"""

df = pd.read_sql_query(query, conn)
df['salary_category'] = np.where(df['salary'] < 100000, 'low', 'high')
df['hire_date'] = pd.to_datetime(df['hire_date'])
df['work_experience'] = ((pd.Timestamp.now() - df['hire_date']).dt.days / 365).round(1)

df.to_sql("employees_transformed", conn, if_exists='replace', index=False)
query = """
select salary_category, avg(salary) as avg_salary, avg(work_experience) as avg_experience from employees_transformed group by salary_category
"""

df_result = pd.read_sql_query(query, conn)
print(df_result)
