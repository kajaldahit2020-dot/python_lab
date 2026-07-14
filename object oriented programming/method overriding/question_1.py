# Create a class called Point that has:
# 	attributes: x_coordinate, y_coordinate.
# 	method: dist_from_origin calculated with formula: sqrt(x^2 + y^2).
# 	Operator: +, - that should add/substract two point with logic (x1+x2, y1+y2).
# 	method: print should return P(x, y).
# 	Override: <, >, <=, >=, == and != that should use dist_from_origin to compare.
# Create two points p_1 with coordinates (3, 4) and p_2 with coordinates (1, 2).
# Use print(p_1), print(p_2) to display the points. Should give P(3, 4) and P(1, 2).
# Create a new point p_3 by adding p_1 and p_2. i.e p_3 = p_1 + p_2. Display p_3.
# Calculate distance of p_1 and p_2 from origin using dist_from_origin method.
# Compare p_1 and p_2 using overridden operators. i.e. p_1 > p_2, p_1 <= p_2 etc.
class Point:
    def __init__ (self, x_coordinate, y_coordinate):
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate
    
    def dist_from_origin(self):
        return (self. x_coordinate ** 2 + self.y_coordinate ** 2) ** 0.5
    
    def __add__(self, other):
        return Point(
            self.x_coordinate + other.x_coordinate,
            self.y_coordinate + other.y_coordinate
        )
    
    def __sub__(self, other):
        return Point(
            self.x_coordinate - other.x_coordinate,
            self.y_coordinate - other.y_coordinate
        )
    
    def __str__ (self):
        return f"P({self.x_coordinate}, {self.y_coordinate})"
    
    def __lt__ (self, other):
        return self.dist_from_origin() < other.dist_from_origin()
    
    def __gt__ (self, other):
        return self.dist_from_origin() > other.dist_from_origin()
    
    def __le__ (self, other):
        return self.dist_from_origin() <= other.dist_from_origin()
    
    def __ge__ (self, other):
        return self.dist_from_origin() >= other.dist_from_origin()
    
    def __eq__ (self, other):
        return self.dist_from_origin() == other.dist_from_origin()
    
    def __ne__ (self, other):
        return self.dist_from_origin() != other.dist_from_origin()
p_1 = Point(3, 4)
p_2 = Point(1, 2)
print(p_1)
print(p_2)

p_3 = p_1 + p_2
print("p_3 =", p_3)

print(p_1.dist_from_origin())
print(p_2.dist_from_origin())

print(p_1 > p_2)
print(p_1 <= p_2)

