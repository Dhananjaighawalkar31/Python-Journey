class Employee:
    def __init__(self,name,employee_id):
        self.name = name
        self.employee_id = employee_id
    def display_details(self):
        print(" Name : ",self.name)
        print(" Employee Id : ",self.employee_id)

class Developer(Employee):
    def __init__(self, name, employee_id,programming_language):
        super().__init__(name, employee_id)
        self.programming_language = programming_language

    def write_code(self):
        # self.display_details()
        print(" Programming Language : ",self.programming_language)    

class Manager(Employee):
    def __init__(self, name, employee_id,team_size):
        super().__init__(name, employee_id)
        self.team_size = team_size

    def manage_team(self):
        # self.display_details()
        print("Team Size:", self.team_size)

d2 = Developer("Priya", "AD102", "Java")
m1 = Manager("Kiran", "AD103", 10)

d2.display_details()
d2.write_code()

m1.display_details()
m1.manage_team()