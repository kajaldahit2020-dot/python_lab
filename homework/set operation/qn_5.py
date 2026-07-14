#Customers who are top buyer of single category only
electronic={"ram", "shysm," "sita", "hari"}
cosmetic={"hari", "sita ", "gita", "rita"}
grocery={"ram","hari", "gita", "rabi"}
single_category=(electronic-cosmetic-grocery)|(cosmetic-grocery-electronic)|(grocery-electronic-cosmetic)
print(f"customers who are top buyer of single category only:{single_category}")