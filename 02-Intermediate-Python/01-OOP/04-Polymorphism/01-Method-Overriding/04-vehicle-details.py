class Vehicle:
    def __init__(self,brand,speed):
        self.brand = brand
        self.speed = speed

    def display_info(self):
        print(f"Brand : {self.brand}")    
        print(f"Speed : {self.speed} kmph")    

class Car(Vehicle):
    def __init__(self, brand, speed,fuel_type):
        super().__init__(brand, speed)  
        self.fuel_type = fuel_type 

    def display_info(self):
        super().display_info()
        print(f"Fuel Type : {self.fuel_type}")

class Bike(Vehicle):
    def __init__(self, brand, speed,has_gear):
        super().__init__(brand, speed)
        self.has_gear = has_gear

    def display_info(self):
        super().display_info()
        print(f"Gears : {self.has_gear}")           

vehicle = Vehicle("Generic", 100)
vehicle.display_info()

car = Car("Toyota", 180, "Petrol")
car.display_info()

bike = Bike("Royal Enfield", 120, True)
bike.display_info()

vehicles = [
    Vehicle("Generic", 100),
    Car("Toyota", 180, "Petrol"),
    Bike("Royal Enfield", 120, True)
]

for vehicle in vehicles:
    vehicle.display_info()
    print("---------------")