students = {
    "Rahul": 85,
    "Arjun": 42,
    "Priya": 76,
    "Sneha": 35,
    "Kiran": 60,
    "Dhananjai": 90
}
toppers = [student for student,marks in students.items() if marks >= 50]

print(toppers)