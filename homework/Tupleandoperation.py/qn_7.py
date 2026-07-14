# Update salary at index 1 to 35000 and display updated salary tuple
employee_salary= (20000, 25000, 30000)
salary_update = list(employee_salary)
salary_update[1]=35000
employee_salary = tuple(salary_update)
print(employee_salary)