class Notification:
    def send_notification(self,message):
        print(f"Sending notification: {message}")

class EmailNotification(Notification):
    def send_notification(self,message,email):
        print(f"Sending Email to: {email}")
        print(f"Message: {message}")

class SMSNotification(Notification):
    def send_notification(self,message,phone_number):
        print(f"Sending SMS to: {phone_number}")
        print(f"Message: {message}")

class PushNotification(Notification):
    def send_notification(self,message,device_id):
        print(f"Sending Push Notification to Device: {device_id}")
        print(f"Message: {message}")

notification = Notification()
notification.send_notification("Welcome!")  

email = EmailNotification()
email.send_notification("Your order is confirmed!", "user@gmail.com")

sms = SMSNotification()
sms.send_notification("Your OTP is 1234", "9876543210")

push = PushNotification()
push.send_notification("New update available!", "DEVICE101")

notifications = [
    Notification(),
    EmailNotification(),
    SMSNotification(),
    PushNotification()
]

notifications[0].send_notification("Welcome!")

notifications[1].send_notification(
    "Your order is confirmed!",
    "user@gmail.com"
)

notifications[2].send_notification(
    "Your OTP is 1234",
    "9876543210"
)

notifications[3].send_notification(
    "New update available!",
    "DEVICE101"
)
    

