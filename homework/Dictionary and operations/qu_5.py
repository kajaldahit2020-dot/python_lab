# Add one more course 'Python' to student's courses and display updated dictionary
student_info={'name': 'Ram', 
              'age': 22, 
              'grade': 'A', 
              'courses': ['DS', 'SQL']
             }
student_info['courses'].append('python')
print(f"student's courses and display update dictionary:", student_info)