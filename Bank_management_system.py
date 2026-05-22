print("Welcome to Indian Supermax Bank")


def show_balance(balance):
    print(f"Your balance is ${balance:.2f}")


def deposit():
    amount = float(input("Enter amount to deposit: "))

    if amount < 0:
        print("Not a valid amount")
        return 0
    else:
        print("Amount deposited successfully")
        return amount


def withdraw(balance):
    amount = float(input("Enter amount to withdraw: "))

    if amount > balance:
        print("Insufficient funds")
        return 0
    elif amount < 0:
        print("Amount must be greater than 0")
        return 0
    else:
        print("Withdrawal successful")
        return amount


def main():
    balance = 0
    is_running = True

    while is_running:

        print("\n1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            show_balance(balance)

        elif choice == "2":
            balance += deposit()

        elif choice == "3":
            balance -= withdraw(balance)

        elif choice == "4":
            is_running = False

        else:
            print("That's not a valid choice")

    print("Thanks, have a good day ahead")

if __name__=='__main__':
    main() 