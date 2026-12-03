def add_numbers(*args):
    sum = 0
    for arg in args:
        sum = sum + arg

    return sum
    

print(add_numbers(10, 20))
print(add_numbers(10, 20, 30))
print(add_numbers(1, 2, 3, 4, 5))
print(add_numbers())

