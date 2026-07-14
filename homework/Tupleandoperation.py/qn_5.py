# Name of employee with lowest salary
employee_salary= (20000, 25000, 30000)
employee_name=('rabindra', 'Bob', 'Charlie')
lowest_salary=min(employee_salary)
lowest_index=employee_salary.index(lowest_salary)
print(employee_name[lowest_index])