# zip employee name and salary tuples into a single list of tuples and display it
employee_salary= (20000, 25000, 30000)
name=('rabindra', 'Bob', 'Charlie')
zip_employee_name=list(zip(employee_salary, name))
print(zip_employee_name)