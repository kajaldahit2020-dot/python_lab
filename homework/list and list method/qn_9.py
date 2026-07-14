# Name of subject in which student scored highest marks
mark_list = [85, 78, 89, 92, 80]
subject_list=("math", "science", "eng", "nep", "social")
highest_marks = max(mark_list)
highest_index= mark_list.index(highest_marks)
subject_name = subject_list[highest_index]
print(subject_name)

