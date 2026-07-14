# All unique customers who are top buyers of at least one category
electronic={"ram", "shysm," "sita", "hari"}
cosmetic={"hari", "sita ", "gita", "rita"}
grocery={"ram","hari", "gita", "rabi"}
at_least_one_category=electronic|cosmetic|grocery
print(f"all unique customers who are top buyers of at one category:{at_least_one_category}")
