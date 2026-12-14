from abc import ABC,abstractmethod
import math
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Circle(Shape):
    def __init__(self,radius):
        super().__init__()
        self.radius = radius

    def area(self):
        return self.radius*self.radius*math.pi

class Rectangle(Shape):
    def __init__(self,length,breadth):
        super().__init__()    
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length*self.breadth  

class Triangle(Shape):
    def __init__(self,base,height):
        super().__init__()
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height           

    
shapes = [
    Circle(5),
    Rectangle(10, 5),
    Triangle(8, 6)
]

for shape in shapes:
    print(f"{type(shape).__name__} Area: {shape.area():.2f}")
    