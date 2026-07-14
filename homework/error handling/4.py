# Write a function get_third_element that accepts a list and returns the third element. Ensure IndexError is handled.
def get_third_element(lst):
    try:
        return lst[2]
    except IndexError:
        print("List has less than 3 elements. ")