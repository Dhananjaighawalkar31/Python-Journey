class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name : ",self.name)   
        print("Age : ",self.age) 

class Employee(Person):
    def __init__(self, name, age,employee_id,salary):
        super().__init__(name, age)        
        self.employee_id = employee_id
        self.salary = salary

    def display_employee(self):
        super().display_person()
        print("employee_id : ",self.employee_id)    
        print("salary : ",self.salary)    
e1 = Employee("Rahul", 25, "AD101", 45000)
e1.display_employee()        