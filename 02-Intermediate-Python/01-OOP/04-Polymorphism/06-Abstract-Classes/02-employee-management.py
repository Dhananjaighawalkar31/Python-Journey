from abc import ABC,abstractmethod

class Employee(ABC):
    def __init__(self,name,employee_id):
        super().__init__()
        self.name = name
        self.employee_id = employee_id

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def display_details(self):
        pass

class FullTimeEmployee(Employee):
    def __init__(self, name, employee_id,monthly_salary):
        super().__init__(name, employee_id)    
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary
    def display_details(self):
        print(f"Name : {self.name}")
        print(f"Employee ID : {self.employee_id}")
        print(f"Salary : {self.calculate_salary()}")
class PartTimeEmployee(Employee):
    def __init__(self, name, employee_id,hours_worked,hourly_rate):
        super().__init__(name, employee_id)
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.hours_worked * self.hourly_rate

    def display_details(self):
        print(f"Name : {self.name}")
        print(f"Employee ID : {self.employee_id}")
        print(f"Salary : {self.calculate_salary()}")
        print(f"Hours Worked : {self.hours_worked}")
        print(f"Hourly Rate : {self.hourly_rate}")

employees = [
    FullTimeEmployee("Rahul", "EMP101", 40000),
    PartTimeEmployee("Priya", "EMP102", 80, 300)
]

for employee in employees:
    employee.display_details()
    print("-------------------")