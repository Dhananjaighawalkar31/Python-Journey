class Student:
    def __init__(self,name,college,marks):
        self.name = name
        self._college = college
        self.__marks = marks
    def display_details(self):
        print(f"Name : {self.name}")    
        print(f"College : {self._college}")    
        print(f"Marks : {self.__marks}")    

    def get_marks(self):
        return self.__marks    
s1 = Student("Rahul", "Malla Reddy", 85)
s1.display_details()
print(s1.name)
print(s1._college)
# print(s1.__marks)
s1._Student__marks = 95

print(s1._Student__marks)   
print(s1.get_marks())