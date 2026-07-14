# Open this file python.txt. Add text I will learn Error Handling Next at end
path = r'/Users/rameshtharu/Desktop/python.text'
with open(path, "a") as file:
    content = file.write("\nI will learn Error Handling Next.")
    print(f"added new content to {path}:{content}character.")
