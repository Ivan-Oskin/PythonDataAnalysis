import sqlite3
import pandas as pd

#2.1-2.3

conn = sqlite3.connect('databases/2/Students.db')
cursor = conn.cursor()
students = pd.read_sql_query("SELECT * FROM Students", conn)
print(students, "\n")

#2.4

new_students = pd.DataFrame(
    {
        'Student_id' : [205, 206, 207],
        'Student_name' : ['Иван', 'Сергей', 'Ульяна'],
        'School_id' : [1,2,3]
    }
)

students = pd.concat([students, new_students], ignore_index=True)
students.to_sql('Students', conn, if_exists='replace', index=False)
print(pd.read_sql_query("SELECT * FROM Students", conn), "\n")

#2.5

students_id = students['Student_id'].tolist()

cars_name = ['Skoda Fabia', 'Lada Granta', 'Renault Logan']

cars = pd.DataFrame(
    {
        'Car' : [cars_name[i%3] for i in range(len(students_id))],
        'Student_id' : students_id
    }
)

cars.to_sql('Cars', conn, if_exists='replace', index=False)

#2.6

query = """
Select s.Student_name, c.Car FROM Students s JOIN Cars c ON s.Student_id = c.Student_id
"""

result = pd.read_sql_query(query, conn)
result.to_excel('databases/2/task2.xlsx', index=False)
print(result, "\n")

conn.close()

