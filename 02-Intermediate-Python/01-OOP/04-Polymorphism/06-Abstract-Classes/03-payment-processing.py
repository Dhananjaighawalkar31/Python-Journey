from abc import ABC,abstractmethod

class Payment(ABC):
    def __init__(self):
        super().__init__()

    @abstractmethod
    def process_payment(self,amount):
        pass

class CreditCardPayment(Payment):
    def __init__(self):
        super().__init__()

    def process_payment(self,amount):
        print("payment was completed using Credit Card.")
        print(f"Amount : {amount}")

class UPIPayment(Payment):
    def __init__(self):
        super().__init__()

    def process_payment(self,amount):
        print("payment was completed using UPI.") 
        print(f"Amount : {amount}")


class CashPayment(Payment):
    def __init__(self):
        super().__init__()

    def process_payment(self,amount):
        print("payment was completed using Cash.") 
        print(f"Amount : {amount}")


def make_payment(payment_method,amount):
    payment_method.process_payment(amount)

payments = [
    CreditCardPayment(),
    UPIPayment(),
    CashPayment()
]

amounts = [1000, 500, 200]

for payment, amount in zip(payments, amounts):
    make_payment(payment, amount)
