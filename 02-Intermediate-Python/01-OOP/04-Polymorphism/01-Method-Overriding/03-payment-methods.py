class Payment:
    def process_payment(self,amount):
        print(f"Print : {amount}")

class CreditCardPayment(Payment):
    def process_payment(self,amount,card_number):
            print(f"Print : {amount}")
            print(f"Print : {card_number}")

class UpiPayment(Payment):
    def process_payment(self,amount,upi_id):
            print(f"Print : {amount}")
            print(f"Print : {upi_id}")         

payment = Payment()
payment.process_payment(1000)               

credit = CreditCardPayment()
credit.process_payment(5000, "1234567890123456")

upi = UpiPayment()
upi.process_payment(2500, "rahul@upi")

payments = [
    Payment(),
    CreditCardPayment(),
    UpiPayment()
]

payments[0].process_payment(1000)
payments[1].process_payment(5000, "1234567890123456")
payments[2].process_payment(2500, "rahul@upi")