# Check if 'address' key is present in student information
student_info={'name': 'Ram', 
              'age': 22, 
              'grade': 'A', 
              'courses': ['DS', 'SQL']
             }
student_information=student_info.keys() #check key is present in student information
print(f"address key is present in student information: ",student_information)
#write answer
is_address_key_present="address" in student_info.keys()
print(is_address_key_present)