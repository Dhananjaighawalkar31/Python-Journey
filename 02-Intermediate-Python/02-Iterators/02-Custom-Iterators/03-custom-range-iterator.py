class CustomRange:
    def __init__(self, start, stop, step):
        if step == 0:
            raise ValueError("Step cannot be zero")

        self.start = start
        self.stop = stop
        self.step = step

    def __iter__(self):
        return self

    def __next__(self):

        # Positive step
        if self.step > 0 and self.start >= self.stop:
            raise StopIteration

        # Negative step
        if self.step < 0 and self.start <= self.stop:
            raise StopIteration

        x = self.start
        self.start += self.step

        return x


# Test 1: Positive step
for num in CustomRange(1, 10, 2):
    print(num)

print("----------")

# Test 2: Negative step
for num in CustomRange(10, 0, -2):
    print(num)

print("----------")

# Test 3: Different starting point
for num in CustomRange(3, 15, 3):
    print(num)

print("----------")

# Test 4: Negative starting number
for num in CustomRange(-5, 5, 2):
    print(num)