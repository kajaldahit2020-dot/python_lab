# Create a new file java.txt. Copy the content of python.txt to java.txt but replacing the text python with java.
path = r'/Users/rameshtharu/Desktop/python.text'
new_path = r'/content/java.text'
with open(path, "r") as file:
    content = file.read()
content_changed = content.replace("Python", "Java")
with open("java.txt", "w") as file:
    file.write(content_changed)
