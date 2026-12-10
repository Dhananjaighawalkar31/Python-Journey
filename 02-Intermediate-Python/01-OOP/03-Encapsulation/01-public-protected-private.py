class Employee:
    def __init__(self,name,department,salary):
        self.name = name
        self._department = department
        self.__salary = salary

    def getSalary(self):
        return self.__salary 

    def display_details(self):
        print(f"Name : {self.name}")
        print(f"Department : {self._department}")
        print(f"Salary : {self.getSalary()}")

e1 = Employee("Rahul", "IT", 45000)
e1.display_details()

e1.name = "Rahul Sharma"
print(e1.name)

e1._department = "HR"
print(e1._department)        

# print(e1.__salary)
print(e1.getSalary())