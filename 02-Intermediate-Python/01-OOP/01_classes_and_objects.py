
# Problem 1: Student Class

class Student:
    def __init__(self, name, age, branch):
        self.name = name
        self.age = age
        self.branch = branch


s1 = Student("Dhanu", 12, "ECE")
s2 = Student("ASD", 12, "CSE")

print("First Problem")
print("\nStudent 1 Details:")
print("Name:", s1.name)
print("Age:", s1.age)
print("Branch:", s1.branch)

print("\nStudent 2 Details:")
print("Name:", s2.name)
print("Age:", s2.age)
print("Branch:", s2.branch)


# Problem 2: Car Class

class Car:
    wheels = 4

    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price


porshe = Car("porshe", "V4", 23456734)
tata = Car("tata", "siera", 68999)
honda = Car("honda", "ct", 123211)

print("\nSecond Problem")

print("\nCar 1:")
print("Brand:", porshe.brand)
print("Model:", porshe.model)
print("Price:", porshe.price)
print("Wheels:", porshe.wheels)

print("\nCar 2:")
print("Brand:", tata.brand)
print("Model:", tata.model)
print("Price:", tata.price)
print("Wheels:", tata.wheels)

print("\nCar 3:")
print("Brand:", honda.brand)
print("Model:", honda.model)
print("Price:", honda.price)
print("Wheels:", honda.wheels)

print("\nClass Attribute Test:")
print("Car wheels:", Car.wheels)


# Problem 3: Employee Class

class Employee:
    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

    def display_details(self):
        print("Employee ID:", self.employee_id)
        print("Name:", self.name)
        print("Salary:", self.salary)


emp1 = Employee(101, "ABC", 123)
emp2 = Employee(102, "CVB", 1234)
emp3 = Employee(103, "XYZ", 45000)

print("\nThird Problem")

print("\nEmployee 1:")
emp1.display_details()

print("\nEmployee 2:")
emp2.display_details()

print("\nEmployee 3:")
emp3.display_details()


# Problem 4: BankAccount Class

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def display_balance(self):
        print("Account holder:", self.account_holder)
        print("Balance:", self.balance)

    def withdraw(self, amount):
        if self.balance - amount < 0 or amount < 0:
            print("Incorrect Balance")
        elif self.balance - amount >= 0:
            self.balance -= amount

    def deposit(self, amount):
        if amount < 0:
            print("Incorrect Balance")
        else:
            self.balance += amount


account1 = BankAccount("Dhanu", 5000)

print("\nFourth Problem")

print("\nInitial Balance:")
account1.display_balance()

print("\nDepositing 2000:")
account1.deposit(2000)
account1.display_balance()

print("\nWithdrawing 1500:")
account1.withdraw(1500)
account1.display_balance()

print("\nTesting Zero Deposit:")
account1.deposit(0)
account1.display_balance()

print("\nTesting Negative Deposit:")
account1.deposit(-500)
account1.display_balance()

print("\nTesting Negative Withdrawal:")
account1.withdraw(-100)
account1.display_balance()

print("\nTesting Insufficient Balance:")
account1.withdraw(100000)
account1.display_balance()

print("\nTesting Zero Withdrawal:")
account1.withdraw(0)
account1.display_balance()


# Problem 5: Rectangle Class

class Rectangle:
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def calculate_area(self):
        return self.length * self.breadth

    def calculate_perimeter(self):
        return 2 * self.length + 2 * self.breadth

    def display_details(self):
        print("Length:", self.length)
        print("Breadth:", self.breadth)
        print("Area:", self.calculate_area())
        print("Perimeter:", self.calculate_perimeter())


r1 = Rectangle(10, 5)
r2 = Rectangle(20, 10)
r3 = Rectangle(15, 8)
r4 = Rectangle(10, 10)

print("\nFifth Problem")

print("\nRectangle 1:")
r1.display_details()

print("\nRectangle 2:")
r2.display_details()

print("\nRectangle 3:")
r3.display_details()

print("\nRectangle 4 (Square):")
r4.display_details()


# Problem 6: Book Class

class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def display_book(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)


book1 = Book("Python Basics", "John", 450)
book2 = Book("Java Programming", "David", 550)
book3 = Book("Machine Learning", "Robert", 650)
book4 = Book("Free Python Guide", "Unknown", 0)

print("\nSixth Problem")

print("\nBook 1:")
book1.display_book()

print("\nBook 2:")
book2.display_book()

print("\nBook 3:")
book3.display_book()

print("\nBook 4:")
book4.display_book()


class Mobile:
    def __init__(self,brand,model,price):
        self.brand = brand
        self.model = model
        self.price = price

    def __str__(self):
        return f"Brand : {self.brand} Model : {self.model} Price : {self.price}"

class Product:
    def __new__(cls):
        print("Object is Created")
        return super().__new__(cls)  
    def __init__(self,product_name,price):
        print("Object is initialized")
        self.product_name = product_name
        self.price = price
p1 = Product("Laptop", 65000)
p2 = Product("Mobile", 30000)
p3 = Product("Headphones", 2500)        

class ShoppingCart:
    def __init__(self):
        self.list = []
        self.bill_amount = 0

    def add_product(self,product_name,price):
        self.list.append({"product_name": product_name, "price": price})
        self.bill_amount += price

    def remove_product(self,product_name):
        
        for i in self.list:
            if i["product_name"] == product_name:
                self.bill_amount -= i["price"]
                self.list.remove(i)
                print(product_name, "removed successfully")
                return
        print("Product not found")

    def display_cart(self):
        for i in self.list:
            print(i)

    def calculate_total(self):
        return self.bill_amount    

# Test cases

cart = ShoppingCart()

cart.add_product("Laptop", 65000)
cart.add_product("Mobile", 30000)
cart.add_product("Headphones", 2500)

print("Initial Cart:")
cart.display_cart()
print("Total Bill:", cart.calculate_total())

print("\nRemoving Mobile:")
cart.remove_product("Mobile")

print("\nUpdated Cart:")
cart.display_cart()
print("Total Bill:", cart.calculate_total())

print("\nRemoving non-existing product:")
cart.remove_product("Tablet")

print("\nFinal Bill:", cart.calculate_total())

class SalaryEmployee:
    company_name = "Adaps"
    employees = []
    def __init__(self,employee_id,name,salary):
        self.employees.append({"employee_id":employee_id,"name":name,"salary":salary})

    def increase_salary(self,percentage,employee_id):
        if(percentage<=0):
            return 
        for emp in self.employees:
            if emp["employee_id"] == employee_id:
                emp["salary"] += emp["salary"]*percentage/100
            print("Salary updated successfully")    

    def display_details(self):
        for emp in self.employees:
            print(emp) 

emp1 = SalaryEmployee(101, "Rahul", 30000)
emp2 = SalaryEmployee(102, "Priya", 40000)
emp3 = SalaryEmployee(103, "Kiran", 50000)

emp1.increase_salary(10, 101)
emp2.increase_salary(20, 102)

emp1.display_details()           

