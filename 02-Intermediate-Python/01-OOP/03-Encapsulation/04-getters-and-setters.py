class Student:
    def __init__(self,name,age,marks):
        self.name = name
        self.age = age
        self.__marks = marks

    def get_marks(self):
        return self.__marks    

    def set_marks(self,new_marks):
        if(new_marks > 100 or new_marks < 0):
            print("Invalid marks")
            return 
        
        self.__marks = new_marks
        print("Marks updated successfully.")

    def display_details(self):
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Marks : {self.__marks}")
student = Student("Rahul", 22, 85)
student.display_details()

print(student.get_marks())

student.set_marks(95)
print(student.get_marks())

student.set_marks(-10)
print(student.get_marks())

student.set_marks(110)
print(student.get_marks())

student.set_marks(0)
print(student.get_marks())