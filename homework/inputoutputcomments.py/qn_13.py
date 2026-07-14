# Ask user for mass and length of a cube. Calculate and display its density (d = m/v)
mass =float(input("Enter the mass of the cube: "))
length =float(input("Enter the length of the cube: "))
volume =length **3
density =mass / volume
print(f"The density of the cube is {density:.2f}")
