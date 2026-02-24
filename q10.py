# ATM Simulation Program

balance = 10000  # Initial balance
MIN_BALANCE = 500  # Minimum required balance

while True:
    print("\nATM SIMULATOR")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        # Display current balance
        print(f"Current balance: ₹{balance:.2f}")

    elif choice == "2":
        # Deposit money
        amount = float(input("Enter amount to deposit: "))
        if amount > 0:
            balance += amount
            print("Deposit successful!")
            print(f"New balance: ₹{balance:.2f}")
        else:
            print("Invalid deposit amount!")

    elif choice == "3":
        # Withdraw money with balance checks
        amount = float(input("Enter amount to withdraw: "))
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount > balance:
            print("Insufficient balance!")
        elif balance - amount < MIN_BALANCE:
            print(f"Cannot withdraw! Minimum balance of ₹{MIN_BALANCE} must be maintained.")
        else:
            balance -= amount
            print("Withdrawal successful!")
            print(f"New balance: ₹{balance:.2f}")

    elif choice == "4":
        print("Thank you for using the ATM. Goodbye!")
        break

    else:
        print("Invalid choice! Please select a valid option (1-4).")