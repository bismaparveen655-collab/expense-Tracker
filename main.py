import json
import os

FILENAME = "expenses.json"

# Load expenses from file
if os.path.exists(FILENAME):
    with open(FILENAME, "r") as file:
        expenses_list = json.load(file)
else:
    expenses_list = []


def save_data():
    with open(FILENAME, "w") as file:
        json.dump(expenses_list, file, indent=4)


print("=" * 40)
print("      Expense Tracker")
print("=" * 40)

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Delete Expense")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        date = input("Enter date (YYYY-MM-DD): ")
        category = input("Enter category: ")

        try:
            amount = float(input("Enter amount: "))
        except ValueError:
            print("Please enter a valid amount.")
            continue

        expense = {
            "date": date,
            "category": category,
            "amount": amount
        }

        expenses_list.append(expense)
        save_data()

        print("✓ Expense added successfully!")

    elif choice == "2":
        if not expenses_list:
            print("No expenses found.")
        else:
            print("\n----- Expenses -----")
            for i, expense in enumerate(expenses_list, start=1):
                print(
                    f"{i}. Date: {expense['date']} | "
                    f"Category: {expense['category']} | "
                    f"Amount: ${expense['amount']:.2f}"
                )

    elif choice == "3":
        total = sum(expense["amount"] for expense in expenses_list)
        print(f"\nTotal Expenses: ${total:.2f}")

    elif choice == "4":
        if not expenses_list:
            print("No expenses to delete.")
        else:
            for i, expense in enumerate(expenses_list, start=1):
                print(
                    f"{i}. {expense['date']} | "
                    f"{expense['category']} | "
                    f"${expense['amount']:.2f}"
                )

            try:
                index = int(input("Enter expense number to delete: "))
                if 1 <= index <= len(expenses_list):
                    deleted = expenses_list.pop(index - 1)
                    save_data()
                    print("✓ Expense deleted successfully!")
                else:
                    print("Invalid number.")
            except ValueError:
                print("Please enter a valid number.")

    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice.")