# Create a class BankAccount that has:
# 	attributes: owner, __balance (private attribute with default value 0).
# 	methods: deposit, withdraw, get_balance, transfer.
# 		deposit to add amount to balance if it's is +ve.
# 		withdraw to subtract amount from balance if it's +ve and less than balance.
# 		get_balance to display current balance.
# 		transfer to transfer amount from one account to another.
# Create two accounts account_1 with owner Rabindra and account_2 with owner John.
# 	Deposit 1000 to account_1 and 500 to account_2.
# 	Withdraw 200 from account_1 and 100 from account_2.
# 	Transfer 200 from account_1 to account_2.
class BankAccount:
 def __init__ (self, owner, __balance = 0):
        self.owner = owner
        self. __balance = __balance
 
 def deposit(self, amount):
    if amount > 0:
        self.__balance += amount
 
 def withdraw(self, amount):
    if amount > 0 and amount<= self.__balance:
        self.__balance -= amount
 
 def get_balance(self):
    return (self.owner,"balance:", self.__balance)
 
 def transfer(self, amount, other_account):
    if amount > 0 and amount <= self.__balance:
        self.__balance -= amount
        other_account.__balance += amount

account_1 = BankAccount("Rabindra") #1000-200-200=600
account_2 = BankAccount("jhon")     #500-100+200=600
account_1.deposit(1000)
account_2.deposit(500)
account_1.withdraw(200)
account_2.withdraw(100)
account_1.transfer(200, account_2)
account_1.get_balance()
account_2.get_balance()




