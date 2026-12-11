class Employee:
    def __init__(self, name):
        self.name = name

    def calculate_salary(self):
        pass


class FullTimeEmployee(Employee):
    def __init__(self, name, monthly_salary):
        super().__init__(name)
        self.monthly_salary = monthly_salary

    def calculate_salary(self):
        return self.monthly_salary


class PartTimeEmployee(Employee):
    def __init__(self, name, hours_worked, hourly_rate):
        super().__init__(name)
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.hours_worked * self.hourly_rate


class ContractEmployee(Employee):
    def __init__(self, name, project_payment):
        super().__init__(name)
        self.project_payment = project_payment

    def calculate_salary(self):
        return self.project_payment


employees = [
    FullTimeEmployee("Rahul", 40000),
    PartTimeEmployee("Priya", 80, 300),
    ContractEmployee("Amit", 60000)
]

for employee in employees:
    print(f"{employee.name}'s Salary: {employee.calculate_salary()}")