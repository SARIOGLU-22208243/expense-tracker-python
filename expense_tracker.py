expenses = []

def show_menu():
    print("\n--- EXPENSE TRACKER ---")
    print("1. Add Expense")
    print("2. Show All Expenses")
    print("3. Show Total Expense")
    print("4. Show Category Totals")
    print("5. Exit")

def add_expense():
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    expense = {
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    print("Expense added.")

def show_expenses():
    if not expenses:
        print("No expenses yet.")
        return

    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. {expense['category']} - {expense['amount']} TL")

def show_total():
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total expense: {total} TL")

def show_category_totals():
    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    print("\nCategory totals:")
    for category, total in category_totals.items():
        print(f"{category}: {total} TL")

while True:
    show_menu()

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        show_expenses()
    elif choice == "3":
        show_total()
    elif choice == "4":
        show_category_totals()
    elif choice == "5":
        print("Program closed.")
        break
    else:
        print("Invalid choice.")
