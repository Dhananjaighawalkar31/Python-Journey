class Father:
    def father_skills(self):
        print("Father: Knows Java and Python")

class Mother:
    def mother_skills(self):
        print("Mother: Knows Cooking and Gardening")        

class Child(Father,Mother):
    def child_skills(self):
        print("Child: Knows JavaScript and SQL")

    def family_skills(self):
        super().father_skills()
        super().mother_skills()
        # self.father_skills()
        # self.mother_skills()
        self.child_skills()    

c1 = Child()
# c1.father_skills()
c1.family_skills()       