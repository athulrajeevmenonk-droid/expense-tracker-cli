def main():

    expenses = []

    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")
        if choice == '1':
            amount = float(input("Enter expense amount: "))
            category = input("Enter expense category: ")
            date = input("Enter expense date (YYYY-MM-DD): ")
            expenses.append({'amount':amount, 'category':category, 'date':date})

        elif choice == '2':
            if not expenses:
                print("No expenses recorded yet.")
            else:
                for index, item in enumerate(expenses, start=1):
                    print(f"{index}. Rs{item['amount']:.2f} | {item['category']} | {item['date']}")

        elif choice == '3':
            print("Exiting program.....")
            break

        else:
            print("Invalid input, try again!")

main()