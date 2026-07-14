# 2...Daaraz found that their top electronic gadget buyer's are ram, shyam, sita, hari. Cosmetic buyers are hari, sita, gita, rita. Top grocery buyer's are ram, hari, gita and rabi. Find:
# Customers are top buyers of all electronics, cosmetics and groceries
electronic={"ram", "shysm," "sita", "hari"}
cosmetic={"hari", "sita ", "gita", "rita"}
grocery={"ram","hari", "gita", "rabi"}
customers_top_buyers= electronic & cosmetic & grocery
print(f"customer are top buyers of all electronics, cosmetics, groceries: {customers_top_buyers}")
