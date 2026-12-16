from datetime import date
import csv
import os
FILENAME = "expenses.csv"

def load_expenses():
    if not os.path.exists(FILENAME):
        return []
    expenses = []

    with open(FILENAME, mode = "r", encoding = "utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)
    
    return expenses

def save_expense(expense):
    file_exists = os.path.exists(FILENAME)
    fieldnames = ["amount", "category", "date"]

    with open(FILENAME, mode = "a", newline = "", encoding = "utf-8") as file:
        writer = csv.DictWriter(file, fieldnames = fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow(expense)


def main():

    expenses = load_expenses()

    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Summary")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()
        if choice == '1':
            try: 
                amount = float(input("Enter expense amount: "))
            except ValueError:
                print("Please enter a number.")
                continue
            if amount > 0:
                category = input("Enter expense category: ").strip()
                if category == "" :
                    category = "Miscellaneous"
                expense_date = input("Enter expense date (YYYY-MM-DD): ").strip()
                if expense_date == "" :
                    expense_date = date.today().isoformat()
                new_expense = {'amount':amount, 'category':category, 'date':expense_date}
                expenses.append(new_expense)
                save_expense(new_expense)
            else: 
                print("Invalid amount, try again!")

        elif choice == '2':
            if not expenses:
                print("No expenses recorded yet.")
            else:
                for index, item in enumerate(expenses, start=1):
                    print(f"{index}. Rs{item['amount']:.2f} | {item['category']} | {item['date']}")

        elif choice == '3':
            if not expenses:
                print("No expenses recorded yet.")
            else:
                grand_total = 0.0
                category_total = {}
                for item in expenses:
                    grand_total += item['amount']
                    cat = item['category'].title()
                    category_total[cat] = category_total.get(cat, 0.0) + item['amount']

                for category, total in category_total.items():
                    print(f"{category}: Rs{total:.2f}")
                print(f"Grand total: {grand_total:.2f}")

        elif choice == '4':
            print("Exiting program.....")
            break

        else:
            print("Invalid input, try again!")

if __name__ == "__main__":
    main()