# Ask user for a book name and check if its present in list
books_details=["harry_potter", "lord_of-rings", "harry_potter"]
books=input("enter book name: ")
if books in books_details:
 print("book is present in the list.")
else:
 print("book is not present in the list.")
