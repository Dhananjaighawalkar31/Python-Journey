class Calculator:
    def add_numbers(self,*args):
        sum = 0;
        for i in args:
            sum += i
        return sum

    def display_details(self,**kwargs):
        print(kwargs)   

c = Calculator()
c.display_details(name="dhanu",age=12)            