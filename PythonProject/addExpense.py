
expenses = []

def addExpense():
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print("Expense added successfully!")

def showExpenses():
    for expense in expenses:
        print(expense["name"], "-", expense["amount"], "-", expense["category"])

def totalExpense():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("Total Expense:", total)

def categoryExpense():
    category = input("Enter category: ")
    total = 0

    for expense in expenses:
        if expense["category"].lower() == category.lower():
            total += expense["amount"]

    print("Total in", category, ":", total)


print("Welcome to Expense Tracker!")

while True:
    print("\n1. Add Expense")
    print("2. Show Expenses")
    print("3. Total Expense")
    print("4. Category Expense")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        addExpense()
    elif choice == 2:
        showExpenses()
    elif choice == 3:
        totalExpense()
    elif choice == 4:
        categoryExpense()
    elif choice == 5:
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
