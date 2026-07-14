# 2.Write a function get_rectangle_area_perimeter(length, width) to calculate and return area and perimeter of a rectangle based on length and width.
def get_rectangle_area_perimetr(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter

area_1, perim_1=get_rectangle_area_perimetr(6, 6)
area_1, perim_2=get_rectangle_area_perimetr(2, 2)
print("Area =", area_1)
print("Perimeter =", perim_1)
