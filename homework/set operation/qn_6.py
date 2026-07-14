# Customers who are top buyers of exactly two categories
electronic={"ram", "shysm," "sita", "hari"}
cosmetic={"hari", "sita ", "gita", "rita"}
grocery={"ram","hari", "gita", "rabi"}
exactly_two=(electronic&cosmetic-grocery)|(cosmetic&grocery-electronic)|(grocery&electronic-cosmetic)
print(f"customer who are top buyers of exactly two categories:{exactly_two}")