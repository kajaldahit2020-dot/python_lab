# Ask user for a file name in format file.ext. Extract and display file extension from it
file=input("file name in format file.ext: ")
extention=file.split(".")[-1]
print("file extension: ",extention)