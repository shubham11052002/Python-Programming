
transactions = []

# Add Income
def addIncome():
    title = input("Enter income source: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")

    transaction = {
        "title": title,
        "amount": amount,
        "category": category,
        "type": "Income"
    }

    transactions.append(transaction)
    print("Income added successfully!")


# Add Expense
def addExpense():
    title = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")

    transaction = {
        "title": title,
        "amount": amount,
        "category": category,
        "type": "Expense"
    }

    transactions.append(transaction)
    print("Expense added successfully!")


# View All Transactions
def viewTransactions():

    if len(transactions) == 0:
        print("No transactions found")
        return

    for index, item in enumerate(transactions):
        print("\nTransaction:", index + 1)
        print("Title:", item["title"])
        print("Amount:", item["amount"])
        print("Category:", item["category"])
        print("Type:", item["type"])


# Search by Category
def searchCategory():

    category = input("Enter category to search: ").lower()

    found = False

    for item in transactions:
        if item["category"].lower() == category:
            print(item)
            found = True

    if not found:
        print("No transaction found")


# Calculate Total Income
def totalIncome():

    total = 0

    for item in transactions:
        if item["type"] == "Income":
            total += item["amount"]

    return total


# Calculate Total Expenses
def totalExpenses():

    total = 0

    for item in transactions:
        if item["type"] == "Expense":
            total += item["amount"]

    return total


# Check Balance
def checkBalance():

    income = totalIncome()
    expense = totalExpenses()

    balance = income - expense

    print("Total Income:", income)
    print("Total Expenses:", expense)
    print("Available Balance:", balance)


# Highest Expense
def highestExpense():

    expenses = []

    for item in transactions:
        if item["type"] == "Expense":
            expenses.append(item)

    if len(expenses) == 0:
        print("No expenses found")
        return

    highest = max(expenses, key=lambda x: x["amount"])

    print("Highest Expense:", highest["title"])
    print("Amount:", highest["amount"])


# Delete Transaction
def deleteTransaction():

    viewTransactions()

    if len(transactions) == 0:
        return

    try:
        number = int(input("Enter transaction number to delete: "))

        if 1 <= number <= len(transactions):
            transactions.pop(number - 1)
            print("Transaction deleted successfully!")
        else:
            print("Invalid transaction number")

    except ValueError:
        print("Please enter a valid number")


# Show Unique Categories
def showCategories():

    categories = set()

    for item in transactions:
        categories.add(item["category"])

    print("Available Categories:", categories)


# Main Menu
while True:

    print("\n===== PERSONAL EXPENSE TRACKER =====")

    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. Search Category")
    print("5. Check Balance")
    print("6. Highest Expense")
    print("7. Delete Transaction")
    print("8. Show Categories")
    print("9. Exit")

    try:
        choice = int(input("\nEnter your choice: "))

        if choice == 1:
            addIncome()

        elif choice == 2:
            addExpense()

        elif choice == 3:
            viewTransactions()

        elif choice == 4:
            searchCategory()

        elif choice == 5:
            checkBalance()

        elif choice == 6:
            highestExpense()

        elif choice == 7:
            deleteTransaction()

        elif choice == 8:
            showCategories()

        elif choice == 9:
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number or amount")
