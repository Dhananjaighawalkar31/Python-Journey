class BankAccount:

    def __init__(self, account_holder, initial_balance):
        self.account_holder = account_holder
        self.__balance = initial_balance

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount.")
            return

        self.__balance += amount
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount.")
            return

        if amount > self.__balance:
            print("Insufficient balance.")
            return

        self.__balance -= amount
        print("Withdrawal successful.")

    def display_balance(self):
        print(f"Account Holder: {self.account_holder}")
        print(f"Balance: {self.__balance}")


# Creating an account
account = BankAccount("Rahul", 5000)

# Test Case 1: Initial balance
account.display_balance()

# Test Case 2: Deposit
account.deposit(1500)
account.display_balance()

# Test Case 3: Successful withdrawal
account.withdraw(2000)
account.display_balance()

# Test Case 4: Insufficient balance
account.withdraw(6000)
account.display_balance()

# Test Case 5: Invalid deposit
account.deposit(-500)
account.display_balance()

# Test Case 6: Invalid withdrawal
account.withdraw(-200)
account.display_balance()