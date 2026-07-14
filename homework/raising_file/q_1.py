# Write a function can_drink that takes age and checks if user can drink. If user is 18+, return True else return False. Note: You need to raise TypeError if age is not integer value, ValueError if age is below 0, AssertionError if age is above 100.
def can_drink(age):
    if not isinstance(age, int):
        raise TypeError("Age must be an integer.")
    if age < 0:
        raise ValueError("Age cannot be negative.")
    assert age <= 100, "Age cannot be above 100."
    if age >= 18:
        return True
    else:
        return False
    
can_drink('appl')