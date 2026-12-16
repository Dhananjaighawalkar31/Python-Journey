class NumberIterator:
    def __init__(self,limit):
        self.limit = limit
        self.num = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.num>self.limit:
            raise StopIteration
        x = self.num
        self.num += 1
        return x 

ni = NumberIterator(5)
print(next(ni))
print(next(ni))
print(next(ni))
print(next(ni))
print(next(ni))
print(next(ni))
       
