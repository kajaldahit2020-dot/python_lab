# Find HCF and LCM of list of numbers using math library.
import math
numbers = [12, 18, 24]
hcf = math.gcd(*numbers)
print("hcf=", hcf)

lcf = math.lcm(*numbers)
print("lcf=", lcf)
