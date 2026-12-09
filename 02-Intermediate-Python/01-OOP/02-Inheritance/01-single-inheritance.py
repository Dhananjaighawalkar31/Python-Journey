class Vehicle:
    def __init__(self,brand,year):
        self.brand = brand
        self.year = year

    def display(self):
        print("Vehicle Brand : ",self.brand)
        print("Vehicle Year : ",self.year)

class Car(Vehicle):
    def __init__(self,brand,year,model,price):
        super().__init__(brand,year)
        self.model = model
        self.price = price
    def display(self):
        # print("Car brand : ",self.brand)
        # print("Car year : ",self.year)   
        super().display()
        print("Car price : ",self.price)
        print("Car model : ",self.model)    

vehicle = Vehicle("honda",2020)
c1 = Car("honda",2020,"ct",1234567)
c2 = Car("mahindra",2024,"thar",2234567)
c1.display()
c2.display()
