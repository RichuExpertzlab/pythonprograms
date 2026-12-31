balance = 5000

while True:
    print("\n===== ATM MENU =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        amount = float(input("Enter deposit amount: ")) 

        if amount > 0:
            balance = balance + amount
            print("Amount deposited successfully")
        else:
            print("Invalid amount")

    elif choice == "2":
        amount = float(input("Enter withdrawal amount: ")) 

        if amount <= 0:
            print("Enter a valid amount")

        elif amount > balance:
            print("Insufficient balance")

        else:
            balance = balance - amount
            print("Please collect your cash")

    elif choice == "3":
        print("Available Balance:", balance)

    elif choice == "4":
        print("Thank you for using ATM")
        break

    else:
        print("Invalid choice")