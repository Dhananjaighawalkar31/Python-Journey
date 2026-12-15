class ReverseIterator:
    def __init__(self,limit):
        self.limit = limit
        self.num = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.num<1:
            raise StopIteration

        x = self.num
        self.num = self.num -1
        return x 
    
reverse = ReverseIterator(5)

for num in reverse:
    print(num)