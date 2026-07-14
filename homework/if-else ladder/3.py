#Ask user for three sides of a triangle and display type of triangle in format: This is an isosceles triangle. (Rule: All sides equal => Equilateral, Two sides equal => Isosceles, No sides equal => Scalene)a = float(input("Enter first side: "))
side1 = float(input("Enter first side: "))
side2 = float(input("Enter second side: "))
side3 = float(input("Enter third side: "))
if side1 == side2 == side3:
    print(f"This is an equilateral triangle.")
elif side1 == side2 or side2 == side3 or side1 == side3:
    print(f"This is an isosceles triangle.")
else:
    print(f"This is a scalene triangle.")

