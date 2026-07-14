# Create a text file python.txt on your desktop and write short essay about python on it.
path = r'/Users/rameshtharu/Desktop/python_lab/python.text'
with open(path, "w") as file:
    content=file.write("python is high level programming language.It is easy to learn and use.")
    print(content)
