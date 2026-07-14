# Write a function that takes mass in kg and volume in cubic meter and returns density. Ensure ZeroDivisionError and TypeError is handled.
def density(mass, volume):
    try:
        density =  mass / volume
        print(density)
        return density
    except ZeroDivisionError:
        print("Volume cannot be zero.")
    except TypeError:
        ("Mass and volume must be numbers.")
