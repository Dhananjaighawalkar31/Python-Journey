class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def display_person(self):
        print(" Name: ",self.name," Age: ",self.age)

class Employee(Person):
    def __init__(self, name, age,employee_id,salary):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.salary = salary

    def display_employee(self):
        print(" employee_id : ",self.employee_id," salary ",self.salary)

class Developer(Employee):
    def __init__(self,name,age,employee_id,salary,programming_language):
        super().__init__(name,age,employee_id,salary)
        self.programming_language = programming_language

    def display_developer(self):
        self.display_person()
        self.display_employee()
        print(" programming_language : ",self.programming_language)

d1 = Developer("Rahul", 25, "AD101", 45000, "Python")
d1.display_developer()
d2 = Developer("Priya", 23, "AD102", 55000, "Java")
d2.display_developer()