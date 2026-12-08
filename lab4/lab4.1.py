import sqlite3

def create_db():
    with open('databases/1/SQL.txt', 'r', encoding='utf-8') as file:
        sql_commands = file.read()
    cursor.executescript(sql_commands)
    conn.commit()

#1.1

conn = sqlite3.connect('databases/1/test.db')
cursor = conn.cursor()

cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='Teacher';")
table_exists = cursor.fetchone()
if table_exists:
    cursor.execute("SELECT COUNT(*) FROM Teacher;")
    count = cursor.fetchone()[0]
    if not(count > 0):
        create_db()
else:
    create_db()

#1.2

cursor.execute("SELECT sqlite_version();")
db_version = cursor.fetchone()[0]

print("Версия бд: ", db_version)

#1.3

cursor.execute("""
    UPDATE Teacher 
    SET Experience = (ABS(RANDOM()) % 10)
    WHERE Experience IS NULL
""")

conn.commit()

#1.4

print("1.4A: \nДанные по школе\n")

cursor.execute("SELECT School_Id, School_Name, Place_Count FROM School;")
schools = cursor.fetchall()

for school in schools:
    print("ID школы:", school[0])
    print("Название школы:", school[1])
    print("Количество мест:", school[2], "\n")

print("Данные по учителю\n")

cursor.execute("""
    SELECT Teacher_Id, Teacher_Name, School_Id, Joining_Date, Speciality, Salary, Experience 
    FROM Teacher;
""")
teachers_1_4A = cursor.fetchall()

for t in teachers_1_4A:
    print("ID Учителя:", t[0])
    print("Имя учителя:", t[1])
    print("ID школы:", t[2])
    print("Дата начала работы:", t[3])
    print("Специализация:", t[4])
    print("Зарплата:", t[5])
    print("Опыт работы:", t[6], "\n")

print("1.4B: \n")

query = """
    SELECT 
        t.Teacher_Id, 
        t.Teacher_Name, 
        t.School_Id, 
        s.School_Name, 
        t.Joining_Date, 
        t.Speciality, 
        t.Salary, 
        t.Experience
    FROM Teacher t
    JOIN School s ON t.School_Id = s.School_Id;
"""
cursor.execute(query)
teachers = cursor.fetchall()

for t in teachers:
    print("ID Учителя:", t[0])
    print("Имя учителя:", t[1])
    print("ID школы:", t[2])
    print("Название школы:", t[3])
    print("Дата начала работы:", t[4])
    print("Специализация:", t[5])
    print("Зарплата:", t[6])
    print("Опыт работы:", t[7], "\n")

conn.close()



