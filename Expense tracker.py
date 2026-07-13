import csv
import json

expenses = []

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Save to CSV")
    print("5. Save to JSON")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        date = input("Enter date (DD-MM-YYYY): ")
        category = input("Enter category: ")
        amount = float(input("Enter amount: "))
        description = input("Enter description: ")

        expense = {
            "Date": date,
            "Category": category,
            "Amount": amount,
            "Description": description
        }

        expenses.append(expense)
        print("Expense Added Successfully!")

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses found.")
        else:
            for e in expenses:
                print(e)

    elif choice == "3":
        total = 0
        for e in expenses:
            total += e["Amount"]
        print("Total Expense:", total)

    elif choice == "4":
        with open("expenses.csv", "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["Date", "Category", "Amount", "Description"])
            writer.writeheader()
            writer.writerows(expenses)
        print("Saved to expenses.csv")

    elif choice == "5":
        with open("expenses.json", "w") as file:
            json.dump(expenses, file, indent=4)
        print("Saved to expenses.json")

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
