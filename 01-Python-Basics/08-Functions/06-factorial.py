def fact(a):
    k = 1
    for i in range(1,a+1):
        k = i * k
    return k    

print(fact(5))
print(fact(15))
print(fact(12))
    