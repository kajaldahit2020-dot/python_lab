# Create a folder all_doc. Inside it create multiple python and doc files manually. Write a program that separates python and doc files into two different folder python_files and doc_files respectively. At end display number of files moved to each folder.
import os
import shutil

py_count = 0
doc_count = 0

# Create folders
os.makedirs("python_files", exist_ok=True)
os.makedirs("doc_files", exist_ok=True)

# Read all files from all_doc folder
files = os.listdir("all_doc")

for file in files:
    if file.endswith(".py"):
        shutil.move("all_doc/" + file, "python_files/" + file)
        py_count += 1

    elif file.endswith(".doc"):
        shutil.move("all_doc/" + file, "doc_files/" + file)
        doc_count += 1

print("Python files moved:", py_count)
print("Doc files moved:", doc_count)