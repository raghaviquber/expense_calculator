expense_l=[]
while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3.See Total Expense")
    print("4. Exit")
    choice = input("Enter your choice (1-4): ")
    if choice == '1':
        date=input("Enter date (YYYY-MM-DD): ")
        category=input("Enter category (e.g., Food, Transport): ")
        amount=float(input("Enter amount: "))
        expense={'date':date,'category':category,'amount':amount}
        expense_l.append(expense)
        print("Expense added successfully!")
    elif choice == '2':
        if not expense_l:
            print("No expenses recorded.")
        else:
            print("Expenses:")
            count=1
            for exp in expense_l:
                print(f"Date: {exp['date']}, Category: {exp['category']}, Amount: {exp['amount']}")
                count+=1
    elif choice == '3':
        total=sum(exp['amount'] for exp in expense_l)
        print(f"Total Expense: {total}")
    elif choice == '4':
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")