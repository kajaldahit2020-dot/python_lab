# College_1 has course as {'python': {'duration': 3, 'type': 'basic'}, 'java': {'duration': 4, 'type': 'medium'}}. College_2 has course as {'multimedia': {'duration': 2, 'type': 'basic'}, 'javascript': {'duration': 5, 'type': 'advanced'}}. College_1 acquired College_2. Update College_1 course with College_2's and display the updated result
college_1 = {
    'python': {'duration': 3, 'type': 'basic'},
    'java': {'duration': 4, 'type': 'medium'}
     }
college_2 = {
    'multimedia': {'duration': 2, 'type': 'basic'},
    'javascript': {'duration': 5, 'type': 'advanced'}
     }
college_1.update(college_2)
print(college_1)
