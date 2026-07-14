# Calculate and display the size of python.txt and java.txt in KB. (Hint: use os module & AI)
import os
python_file = "/Users/rameshtharu/Desktop/python.txt"
java_file = "/Users/rameshtharu/Desktop/java.txt"
print("Python.txt size:", round(os.path.getsize(python_file) / 1024, 2), "KB")
print("Java.txt size:", round(os.path.getsize(java_file) / 1024, 2), "KB")