import math


class Shape:
    def area(self):
        pass

class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius

    def area(self):
        a = math.pi * self.radius * self.radius   
        print(f"Circle Area: {a}")

class Rectangle(Shape):
    def __init__(self,length,breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        a = self.length * self.breadth
        print(f"Rectangle Area: {a}")

class Triangle(Shape):
    def __init__(self,base,height):
        self.base = base
        self.height = height

    def area(self):
        a = 0.5 * self.base * self.height
        print(f"Triangle Area: {a}")        

obj = [Circle(5),Rectangle(10,5),Triangle(8,6)]

for i in obj:
    i.area()