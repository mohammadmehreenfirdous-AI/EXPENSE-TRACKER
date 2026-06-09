import json
import os

FILE = "data.json"

# load data
def load_data():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

# save data
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

# add transaction
def add_transaction(data):
    t_type = input("Type (income/expense): ").lower()
    amount = float(input("Amount: "))
    category = input("Category: ")

    data.append({
        "type": t_type,
        "amount": amount,
        "category": category
    })

    save_data(data)
    print("✔ Transaction added!")

# view balance
def view_balance(data):
    income = sum(x["amount"] for x in data if x["type"] == "income")
    expense = sum(x["amount"] for x in data if x["type"] == "expense")
    print("\n--- SUMMARY ---")
    print("Income :", income)
    print("Expense:", expense)
    print("Balance:", income - expense)

# view all
def view_all(data):
    print("\n--- ALL TRANSACTIONS ---")
    for i, x in enumerate(data, 1):
        print(f"{i}. {x['type']} - {x['amount']} ({x['category']})")

# main menu
def main():
    data = load_data()

    while True:
        print("\n=== EXPENSE TRACKER ===")
        print("1. Add Transaction")
        print("2. View Balance")
        print("3. View All")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_transaction(data)
        elif choice == "2":
            view_balance(data)
        elif choice == "3":
            view_all(data)
        elif choice == "4":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
