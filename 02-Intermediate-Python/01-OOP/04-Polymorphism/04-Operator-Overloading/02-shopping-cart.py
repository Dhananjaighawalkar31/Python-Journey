class ShoppingCart:
    def __init__(self,amount):
        self.amount = amount

    def __add__(self, other):
        return self.amount + other.amount

    def __sub__(self, other):
        return self.amount - other.amount

x = ShoppingCart(20)
y = ShoppingCart(18)
print(x+y)
print(x-y)
