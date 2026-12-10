class Product:
    def __init__(self,name,price):
        self.name = name
        self.__price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self,new_price):
        if(new_price<=0):
            print("Invalid price")
            return 
        self.__price = new_price
        print("Price updated successfully.")    

    def display_details(self):
        print("Name : ",self.name)
        print("Price : ",self.__price)

product = Product("Laptop", 50000)
product.display_details()

print(product.price) 

product.price = 55000
print(product.price)