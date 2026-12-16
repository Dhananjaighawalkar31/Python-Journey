products = {
    "Keyboard": 850,
    "Mouse": 450,
    "Monitor": 12000,
    "Headphones": 1500,
    "USB Cable": 250,
    "Laptop Stand": 750
}
dic = {name:price for name,price in products.items() if price < 1000}
print(dic)