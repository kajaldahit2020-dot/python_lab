# Record of student is stored as {'9843': {'course': 'Python', 'name': 'Ram', 'present': False}, {'9844': {'course': 'Java', 'name': 'Shyam', 'present': True}}. Using loop, display name of student who are absent in Python class.
students = {
    '9843': {'course': 'Python', 'name': 'Ram', 'present': False},
    '9844': {'course': 'Java', 'name': 'Shyam', 'present': True},
    '9845': {'course': 'Python', 'name': 'Hari', 'present': False}
}

for roll, info in students.items():
    if info['course'] == 'Python' and info['present'] == False:
        print(info['name'])
