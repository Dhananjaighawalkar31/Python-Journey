class BankAccount:
    def __init__(self,account_holder,initial_balance):
        self.__balance = initial_balance
        self.__account_holder = account_holder

    def get_account_holder(self):
        return self.__account_holder
    def get_balance(self):
        return self.__balance  
    def deposit(self,amount):
        if(amount<=0 ):
            print("Invalid amount")
            return   
        self.__balance += amount

    def withdraw(self,amount):
        if(amount <= 0):
            print("Invalid withdrawl amount")
            return 
        if(amount > self.__balance):
            print("Insufficient Balance")
            return 
        self.__balance -= amount    


    def display_account_details(self):
        print(f"Account Holder : {self.__account_holder}")
        print(f"Current Balance : {self.__balance}")

class SavingsAccount(BankAccount):
    def __init__(self,account_holder,initial_balance,interest_rate):
        super().__init__(account_holder,initial_balance)
        self.__interest_rate = interest_rate

    def get_interest_rate(self):
        return self.__interest_rate

    def calculate_interest(self):
        return ( self.__interest_rate * super().get_balance() )/100

    def display_savings_details(self):
        self.display_account_details()
        print(f"Interest Rate is {self.__interest_rate}")
account = SavingsAccount("Rahul", 10000, 5)

account.display_savings_details()

print("\nAccount Holder:", account.get_account_holder())
print("Balance:", account.get_balance())

account.deposit(5000)
print("After deposit:", account.get_balance())

account.withdraw(3000)
print("After withdrawal:", account.get_balance())

account.withdraw(20000)
print("After invalid withdrawal:", account.get_balance())

print("Interest:", account.calculate_interest())
print("Interest Rate:", account.get_interest_rate())        