# Sort the list in descending order based on length of book name and display result.
books_details=["harry_potter", "lord_of-rings", "harry_potter", ...]
reverse_details=sorted(books_details, key=len, reverse=True)
print(reverse_details)