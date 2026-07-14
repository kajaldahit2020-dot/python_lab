# Write a function get_name that accepts a dictionary and returns the value of key name. Ensure KeyError is handled.
def get_name(data):
    try:
        return data["name"]
    except KeyError:
        print("name key not found.")