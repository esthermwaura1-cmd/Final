import json

FILE = "expenses.json"

def load_expenses():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_expenses(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=4)


def add_expense():
    name = input("Expense name: ")
    amount = float(input("Amount: "))
    category = input("Category: ")

    expenses = load_expenses()

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added successfully!")


def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    print("Your Expenses:")
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp['name']} - Ksh {exp['amount']} ({exp['category']})")


def delete_expense():
    expenses = load_expenses()
    view_expenses()

    if not expenses:
        return

    try:
        index = int(input("Enter expense number to delete: ")) - 1
        if 0 <= index < len(expenses):
            removed = expenses.pop(index)
            save_expenses(expenses)
            print(f"Deleted: {removed['name']}")
        else:
            print("Invalid number!")
    except ValueError:
        print("Please enter a valid number!")


def total_expenses():
    expenses = load_expenses()
    total = sum(exp["amount"] for exp in expenses)
    print(f"Total spent: Ksh {total}")

def menu():
    while True:

        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense - Save a new expense")
        print("2. View Expenses - Display all saved expenses")
        print("3. Delete Expense - Remove an expense")
        print("4. Show Total - Calculate total spending")
        print("5. Exit - Close the application")
        print("6. Edit Expense - Change an existing expense")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            delete_expense()

        elif choice == "4":
            total_expenses()

        elif choice == "5":
            break

        elif choice == "6":
            edit_expense()

        else:
            print("Invalid choice")


menu()
def edit_expense():
    expenses = load_expenses()

    if not expenses:
        print("No expenses to edit.")
        return

    view_expenses()

    try:
        index = int(input("Enter expense number to edit: ")) - 1

        if 0 <= index < len(expenses):
            expense = expenses[index]

            print("Leave blank if you don't want to change a field")

            new_name = input(f"New name ({expense['name']}): ")
            new_amount = input(f"New amount ({expense['amount']}): ")
            new_category = input(f"New category ({expense['category']}): ")

            if new_name:
                expense['name'] = new_name

            if new_amount:
                try:
                    expense['amount'] = float(new_amount)
                except ValueError:
                    print("Invalid amount, keeping old value")

            if new_category:
                expense['category'] = new_category

            save_expenses(expenses)
            print("Expense updated successfully!")

        else:
            print("Invalid number.")

    except ValueError:
        print("Please enter a valid number.")
    expenses = load_expenses()

    if not expenses:
        print("No expenses to edit.")
        return

    view_expenses()

    try:
        index = int(input("Enter expense number to edit: ")) - 1

        if 0 <= index < len(expenses):
            expense = expenses[index]

            print("Leave blank if you don't want to change a field")

            new_name = input(f"New name ({expense['name']}): ")
            new_amount = input(f"New amount ({expense['amount']}): ")
            new_category = input(f"New category ({expense['category']}): ")

            if new_name:
                expense['name'] = new_name

            if new_amount:
                try:
                    expense['amount'] = float(new_amount)
                except ValueError:
                    print("Invalid amount, keeping old value")

            if new_category:
                expense['category'] = new_category

            save_expenses(expenses)
            print("Expense updated successfully!")

        else:
            print("Invalid number.")

    except ValueError:
        print("Please enter a valid number.")