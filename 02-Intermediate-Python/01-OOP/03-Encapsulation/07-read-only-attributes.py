class User:
    def __init__(self,user_id,username,email):
        self.__user_id = user_id
        self.__username = username
        self.__email = email

    def get_user_id(self):
        return self.__user_id

    def get_username(self):
        return self.__username

    def get_email(self):
        return self.__email    

    def set_username(self,new_username):
        if not new_username.strip():
            raise ValueError("Invalid Username")
        self.__username = new_username

    def set_email(self,new_email):
        if not new_email.strip():
            raise ValueError("Invalid email")
        self.__email = new_email

    def display_details(self):
        print(f"Username is {self.__username}")
        print(f"UserID is {self.__user_id}")
        print(f"User Email is {self.__email}")

user = User(101, "Rahul", "rahul@gmail.com")
user.display_details()

print(user.get_user_id())

user.set_username("Rahul Sharma")
print(user.get_username())

user.set_email("rahul.sharma@gmail.com")
print(user.get_email())


try:
    user.set_username("   ")
except ValueError as e:
    print(e)

print(user.get_username())


try:
    user.set_email("")
except ValueError as e:
    print(e)

print(user.get_email())