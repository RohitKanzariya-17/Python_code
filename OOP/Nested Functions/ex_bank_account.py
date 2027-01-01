def bank_account(balance):

    def deposit(amount):
        nonlocal balance
        balance += amount
        print("Deposited:", amount)

    def withdraw(amount):
        nonlocal balance

        if amount <= balance:
            balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def check_balance():
        print("Current balance:", balance)

    return deposit, withdraw, check_balance


deposit, withdraw, check_balance = bank_account(5000)

deposit(2000)
withdraw(1000)
check_balance() 