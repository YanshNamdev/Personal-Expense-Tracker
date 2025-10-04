import json
import os

# File name to store data
FILE_NAME = "expenses.json"

# Load data from file
def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

# Save data to file
def save_expenses(expenses):
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=4)

# Add new expense
def add_expense(expenses):
    try:
        amount = float(input("Enter amount: "))
        date = input("Enter date (YYYY-MM-DD): ")
        note = input("Enter note: ")
        category = input("Enter category (optional): ")

        expense = {
            "id": len(expenses) + 1,
            "amount": amount,
            "date": date,
            "note": note,
            "category": category
        }
        expenses.append(expense)
        save_expenses(expenses)
        print("✅ Expense added successfully!")
    except ValueError:
        print("❌ Invalid amount. Please enter a number.")

# View all expenses
def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return
    print("\nAll Expenses:")
    print("-" * 40)
    for exp in expenses:
        print(f"ID: {exp['id']}, Amount: ₹{exp['amount']}, Date: {exp['date']}, Note: {exp['note']}, Category: {exp.get('category','')}")
    print("-" * 40)

# Update expense
def update_expense(expenses):
    try:
        exp_id = int(input("Enter Expense ID to update: "))
        for exp in expenses:
            if exp["id"] == exp_id:
                exp["amount"] = float(input("Enter new amount: "))
                exp["date"] = input("Enter new date (YYYY-MM-DD): ")
                exp["note"] = input("Enter new note: ")
                exp["category"] = input("Enter new category: ")
                save_expenses(expenses)
                print("✅ Expense updated successfully!")
                return
        print("❌ Expense ID not found.")
    except ValueError:
        print("❌ Invalid input. Please enter numbers correctly.")

# Delete expense
def delete_expense(expenses):
    try:
        exp_id = int(input("Enter Expense ID to delete: "))
        for exp in expenses:
            if exp["id"] == exp_id:
                expenses.remove(exp)
                save_expenses(expenses)
                print("✅ Expense deleted successfully!")
                return
        print("❌ Expense ID not found.")
    except ValueError:
        print("❌ Invalid input.")

# Summary report (optional)
def show_summary(expenses):
    total = sum(exp["amount"] for exp in expenses)
    print(f"\n💰 Total Spent: ₹{total}")
    categories = {}
    for exp in expenses:
        cat = exp.get("category", "Uncategorized")
        categories[cat] = categories.get(cat, 0) + exp["amount"]

    print("\nCategory-wise Summary:")
    for cat, amt in categories.items():
        print(f"{cat}: ₹{amt}")

# Main program
def main():
    expenses = load_expenses()

    while True:
        print("\n===== Personal Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. Show Summary")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            update_expense(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            show_summary(expenses)
        elif choice == "6":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
