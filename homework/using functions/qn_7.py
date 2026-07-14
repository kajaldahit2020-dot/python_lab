# Write a function greet() that takes name of student and course enrolled. It has to return Hello, {name}, Welcome to {course} class. Note: If course is not passed it has to be Python in default
def greet(name, course="Python"):
        return f"Hello, {name}, Welcome to {course} class"
print(greet("Ram",))
print(greet("Sita", "Java"))
