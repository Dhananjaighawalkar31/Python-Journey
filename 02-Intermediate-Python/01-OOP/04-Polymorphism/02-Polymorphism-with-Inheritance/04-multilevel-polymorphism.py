class Person:
    def __init__(self,name):
        self.name = name

    def display_info(self):
        print(f"Name : {self.name}")  

class Employee(Person):
    def __init__(self, name,employee_id):
        super().__init__(name)
        self.employee_id = employee_id

    def display_info(self):
        super().display_info() 
        print(f"Employee Id : {self.employee_id}")   

class Manager(Employee):
    def __init__(self, name, employee_id,department):
        super().__init__(name, employee_id)
        self.department = department

    def display_info(self):
        super().display_info()
        print(f"Department : {self.department}")

# Test Case 1: Individual Object Testing

print("----- Person -----")
person = Person("Rahul")
person.display_info()

print("\n----- Employee -----")
employee = Employee("Priya", "EMP101")
employee.display_info()

print("\n----- Manager -----")
manager = Manager("Amit", "EMP102", "IT")
manager.display_info()


# Test Case 2: Runtime Polymorphism

print("\n----- Runtime Polymorphism -----")

people = [
    Person("Rahul"),
    Employee("Priya", "EMP101"),
    Manager("Amit", "EMP102", "IT")
]

for person in people:
    person.display_info()
    print("--------------------")