class Animal:
    def sound(self):
        print("Animals make different sounds.")

class Dog(Animal):
    def sound(self):
        print("Dog barks.")        

class Cat(Animal):
    def sound(self):
        print("Cat meows.")         
animal = Animal()
animal.sound()   
dog = Dog()
dog.sound()     
cat = Cat()
cat.sound()

animals = [Animal(), Dog(), Cat()]

for animal in animals:
    animal.sound()