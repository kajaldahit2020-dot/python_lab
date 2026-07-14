import sqlite3
db_path = r'student_info.db'
connection = sqlite3.connect(db_path)
cursor = connection.cursor()

SQL = """
CREATE table student_info(
id integer,
name text,
address text
);
"""
#cursor.execute(SQL)

insert_sql = """
insert into student_info(id, name, address)
values
(1, 'kajal', 'koteswor')
"""
#cursor.execute(insert_sql)
#connection.commit()

data_to_insert = [
    [2, 'dipshikha', 'KTM'],
    [3, 'rasmita', 'KTM']
]
insert_SQL="insert into student_info(id, name, address) values (?, ?, ?);"
#cursor.executemany(insert_SQL, data_to_insert)
#connection.commit()

select_SQL = "select * from student_info;"
cursor.execute(select_SQL)
result = cursor.fetchall()
print (result)