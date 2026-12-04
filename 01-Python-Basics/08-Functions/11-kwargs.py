def display_details(**kwargs):
    for key , value in kwargs.items():
        print(f"{key} == > {value}")

display_details(name="Dhanu", age=23, city="Hyderabad")        