# Remove age from student information and display updated dictionary
student_info={'name': 'Ram', 
              'age': 22, 
              'grade': 'A', 
              'courses': ['DS', 'SQL']
             }
student_info.pop('age')
print(f"remove age from student information and display updated dictionary:",student_info)