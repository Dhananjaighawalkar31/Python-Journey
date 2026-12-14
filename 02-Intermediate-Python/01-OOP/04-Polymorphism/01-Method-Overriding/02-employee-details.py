class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print(f"Name is {self.name}")    
        print(f"Salary is {self.salary}")  

class Developer(Employee):
    def __init__(self,name,salary,programming_language):
        super().__init__(name,salary)
        self.programming_language = programming_language
            
    def display_details(self):
        super().display_details() 
        print(f"Programming Language is {self.programming_language}")

class Manager(Employee):
    def __init__(self, name, salary,department):
        super().__init__(name, salary)
        self.department = department


    def display_details(self):
        super().display_details()
        print(f"Department is {self.department}")
        
employee = Employee("Rahul", 30000)
employee.display_details()

developer = Developer("Arjun", 60000, "Python")
developer.display_details()

manager = Manager("Priya", 80000, "IT")
manager.display_details()

employees = [
    Employee("Rahul", 30000),
    Developer("Arjun", 60000, "Python"),
    Manager("Priya", 80000, "IT")
]

for employee in employees:
    employee.display_details()
    print("---------------")