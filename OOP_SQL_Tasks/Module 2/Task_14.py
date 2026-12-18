# Abstract Base Class
# Create an abstract Notification class with send(). Implement EmailNotification, SMSNotification, and PushNotification.
from abc import ABC,abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self,message):
        pass

class EmailNotification(Notification):
    def send(self,message):
        print(f"Sending email notification: {message}")

class SMSNotification(Notification):
    def send(self,message):
        print(f"Sending SMS notification: {message}")

class PushNotification(Notification):
    def send(self,message):
        print(f"Sending push notification: {message}")


email = EmailNotification()
sms = SMSNotification()
push = PushNotification()

email.send("Welcome to our application..!")
sms.send("Your otp is 2564")
push.send("you have a new message!")

