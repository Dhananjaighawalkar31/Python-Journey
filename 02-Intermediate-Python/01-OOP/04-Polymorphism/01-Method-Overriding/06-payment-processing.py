class Payment:
    def process_payment(self,amount):
        print(f"Processing generic payment of Rs. {amount}")

class CreditCardPayment(Payment):
    def process_payment(self,amount):
        print(f"Processing Credit Card payment of Rs. {amount}")

class UpiPayment(Payment):
    def process_payment(self,amount):
        print(f"Processing UPI payment of Rs. {amount}")

class CashPayment(Payment):
    def process_payment(self,amount):
        print(f"Processing Cash payment of Rs. {amount}") 


payment = Payment()
payment.process_payment(1000)

credit = CreditCardPayment()
credit.process_payment(5000)

upi = UpiPayment()
upi.process_payment(2500)

cash = CashPayment()
cash.process_payment(1500)

payments = [
    Payment(),
    CreditCardPayment(),
    UpiPayment(),
    CashPayment()
]

amounts = [1000, 5000, 2500, 1500]

for payment, amount in zip(payments, amounts):
    payment.process_payment(amount)


