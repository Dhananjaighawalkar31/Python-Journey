class Book:
    def __init__(self,pages):
        self.pages = pages

    def __add__(self, other):
        return self.pages + other.pages

x = Book(12)
y = Book(12)
print(x+y)        