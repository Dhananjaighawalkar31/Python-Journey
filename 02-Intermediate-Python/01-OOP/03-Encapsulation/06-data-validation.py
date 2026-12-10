class Employee:
    def __init__(self,name,age,salary):
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        if age < 18 or age > 60:
            raise ValueError("Invalid age.")
        if(salary<=0):
            raise ValueError("Invalid salary.")
        self.__name = name
        self.__age = age
        self.__salary = salary

    def get_name(self):
        return self.__name
    def get_age(self):
        return self.__age   
    def get_salary(self):
        return self.__salary

    def set_name(self,name):
        if not name.strip():
            print("Name is Invalid")
            return 
        self.__name = name

    def set_age(self,age):
        if(age <18 or age>60):
            print("Age is Invalid")
            return
        self.__age = age

    def set_salary(self,salary):
        if(salary<=0):
            print("salary is invalid")
            return
        self.__salary = salary    

    def display_details(self):
        print(f"Name is {self.__name}")   
        print(f"Age is {self.__age}")   
        print(f"Salary is {self.__salary}")   


employee = Employee("Rahul", 25, 45000)
employee.display_details()

employee.set_name("Rahul Sharma")
print(employee.get_name())

employee.set_name("")
print(employee.get_name())

employee.set_age(30)
print(employee.get_age())

employee.set_age(65)
print(employee.get_age())

employee.set_salary(60000)
print(employee.get_salary())

employee.set_salary(-5000)
print(employee.get_salary())