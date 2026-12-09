class Person:
    def __init__(self, name, **kwargs):
        self.name = name
        super().__init__(**kwargs)
        print(4)

    def display_name(self):
        print("Name:", self.name)


class Student(Person):
    def __init__(self, college, **kwargs):
        self.college = college
        super().__init__(**kwargs)
        print(2)

    def study(self):
        print("College:", self.college)


class Employee(Person):
    def __init__(self, company, **kwargs):
        self.company = company
        super().__init__(**kwargs)
        print(3)

    def work(self):
        print("Company:", self.company)


class WorkingStudent(Student, Employee):
    def __init__(self, name, college, company, working_hours):
        self.working_hours = working_hours
        super().__init__(
            name=name,
            college=college,
            company=company
        )
        print(1)

    def display_details(self):
        self.display_name()
        self.study()
        self.work()
        print("Working Hours:", self.working_hours)


w1 = WorkingStudent(
    "Rahul",
    "Malla Reddy College",
    "ADAPS",
    6
)

# w1.display_details()