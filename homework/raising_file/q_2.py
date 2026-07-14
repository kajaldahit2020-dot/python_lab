# Create a function get_age that calculates and returns age on passing birth year. Note: You need to raise appropriate exception if birth year is in invalid format or if in future. age that is returned by function has to be integer.
def get_age(birth_year):
    try:
        birth_year = int(birth_year)
        current_year = 2026

        if birth_year > current_year:
            raise ValueError("Birth year cannot be in the future.")
        return (current_year - birth_year)
    except ValueError:
        raise ValueError("Invalid birth year.")