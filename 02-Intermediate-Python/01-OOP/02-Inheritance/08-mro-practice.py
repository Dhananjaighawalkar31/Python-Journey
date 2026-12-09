class A:
    def display(self):
        print("Display from A")
    # pass
class B:
    def display(self):
        print("Display from B")

class C(A,B):
    def display(self):
        return super().display()
    # pass

c1 = C()
c1.display()
# print(C.mro())    
print(C.__mro__)
print(C.mro())