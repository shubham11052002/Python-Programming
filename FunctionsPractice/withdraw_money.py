def withdraw_money(balance, amount):
    if amount <= 0:
        print("Invalid withdrawal amount")
    elif amount > balance:
        print("Insufficient balance")
    else:
        balance = balance - amount
        print("Withdrawal successful!")
        print("Remaining balance:", balance)

withdraw_money(10000, 30000)