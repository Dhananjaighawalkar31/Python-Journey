class CreditCard:
    def pay(self,amount):
        print(f"Paid through CreditCard amount : {amount}")

class UPI:
    def pay(self,amount):
        print(f"Paid through UPI amount : {amount}")

class Cash:
    def pay(self,amount):
        print(f"Paid through Cash amount : {amount}")

def process_payment(payment_method,amount):
    payment_method.pay(amount)

card = CreditCard()
upi = UPI()
cash = Cash()

process_payment(card, 1000)
process_payment(upi, 500)
process_payment(cash, 200)


print("\n----- List Testing -----")

payments = [card, upi, cash]
amounts = [1000, 500, 200]

for payment, amount in zip(payments, amounts):
    process_payment(payment, amount)