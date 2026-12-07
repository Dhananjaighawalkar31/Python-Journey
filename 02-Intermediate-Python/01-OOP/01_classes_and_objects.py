class Student:
    def __init__(self,name,age,branch):
        self.name = name
        self.age = age
        self.branch = branch

s1 = Student("Dhanu",12,"ECE")
s2 = Student("ASD",12,"CSE")

print(s1.name)
print(s2.branch)

class Car:
    wheels = 4
    def __init__(self,brand, model,price):
        self.brand = brand
        self.model = model
        self.price = price

porshe = Car("porshe","V4",23456734)
tata = Car("tata","siera",68999)
honda = Car("honda","ct",123211)

class Employee:
    def __init__(self,employee_id, name,salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

    def display_details(self):
        print(self.employee_id)
        print(self.name)
        print(self.salary)


emp1 = Employee(101,"ABC",123)
emp2 = Employee(102,"CVB",1234)

emp1.display_details()
emp2.display_details()
        