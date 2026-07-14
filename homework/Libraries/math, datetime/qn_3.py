# Assign x_degree = [0, 45, 90, 180] and calculate sin(x), cos(x) and tan(x).
import math
x_degree = [0, 45, 90, 180]

for x in x_degree:
    x_radian = math.radians(x)

    print("Angle:", x, "degrees")
    print("sin =", math.sin(x_radian))
    print("cos =", math.cos(x_radian))
    print("tan =", math.tan(x_radian))
    print()
