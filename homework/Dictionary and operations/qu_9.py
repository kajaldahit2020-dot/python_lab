#Create a copy of this dictionary, update name to 'Bob', grade to 'B' and display both dictionary
student_info={'name': 'Ram', 
              'age': 22, 
              'grade': 'A', 
              'courses': ['DS', 'SQL']
              }
student_copy=student_info.copy()
student_copy['name']='Bob'
student_copy['grade']='B'
print(f"original dictionary:",student_info)
print(f"copied dictionary:",student_copy)