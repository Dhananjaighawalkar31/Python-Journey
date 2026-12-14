class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def __eq__(self, value):
        return self.marks == value.marks

    def __lt__(self, other):
        return self.marks < other.marks

    def __gt__(self, other):
        return self.marks > other.marks
student1 = Student("dhanu",39)
student2 = Student("vikas",23)
student3 = Student("raj",99)

print(student1 == student3)
print(student1 < student2)
print(student2 > student3)    
