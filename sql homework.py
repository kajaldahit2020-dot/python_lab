import sqlite3
db_path = r'employee_info.db'
connection = sqlite3.connect(db_path)
cursor = connection.cursor()

SQL = """
CREATE table employee_info(
name text,
mobile_number text
);
"""
cursor.execute(SQL)

insert_sql = """
insert into employee_info.db(name, mobile_number)
values
('kajal', '9812548640'),
('ramesh shrestha', '9802522046'),
('rabindra sapkota', '9822512126')
"""
cursor.execute(insert_sql)
connection.commit()

select_SQL = "select * from employee_info;"
cursor.execute(select_SQL)
result = cursor.fetchall()
print (result)

update_sql="""
UPDATE employee_info.db
SET mobile = '98172'
WHERE name = 'Ramesh Shrestha';
"""
cursor.execute(update_sql)
connection.commit()

Delete_sql="""
DELETE FROM employee_info.db
WHERE name = 'Rabindra Sapkota'
"""
cursor.execute(Delete_sql)
connection.commit()
