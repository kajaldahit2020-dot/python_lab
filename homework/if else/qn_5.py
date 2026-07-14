#Store customer balance in a variable. Ask user for amount to withdraw. If desired amount is less than total balance display, 123 withdrawn successfully. New Balance: 456 else display Insufficient balance. You only have 123 in your account
balance = 1000  
amount = int(input("Enter amount to withdraw: "))
if amount <= balance:
    print(f"{amount} withdrawn successfully. New Balance: {balance}")
else:
    print(f"Insufficient balance. You only have {balance} in your account")