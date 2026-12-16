names = ["Rahul", "Arjun", "Priya", "Sneha", "Kiran"]

marks = [85, 72, 90, 65, 78]

students = {n:m for n,m in zip(names,marks)}

print(students)